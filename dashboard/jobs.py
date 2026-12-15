"""Job queue for the dashboard: two lanes, both one job at a time.

gpu lane: tela_render.py only (never tela.exe directly), so every part keeps capped_run.py's memory cap, the
          commit >= need-gb gate and the ComfyUI wait. Before a job starts, the GPU must be quiet for
          settings.quiet_s in a row: no tela.exe, no ComfyUI, no GPU script of any project (sysinfo.gpu_quiet).
          Also boards / music (comfy_job.py: starts ComfyUI, runs the step, closes ComfyUI) and story jobs that use
          a local model (Ollama, a localhost OpenAI-compatible server).
cpu lane: qc_grid.py, assemble (+ share copy + post text), voices, board picks. An assemble waits while the same
          story renders.
ai lane:  story jobs with a cloud AI (Claude Code, OpenCode): ai_story.py writes story.py, voices, check.
Stop = kill only the process tree this dashboard started, by PID (taskkill /T), then any of its recorded children
that survived, by PID. Never by process name: the 5 live MT5 terminals share this PC.
State: dashboard/state/jobs.json. Logs: stories/<slug>/tela/dash_<id>.log.
"""
import ctypes
import datetime
import json
import os
import re
import subprocess
import sys
import threading
import time

import review
import sysinfo
from scan import DASH, ENGINE, STORIES, read_json

STATE = os.path.join(DASH, "state")
JOBS = os.path.join(STATE, "jobs.json")
SETTINGS = os.path.join(STATE, "settings.json")
import paths  # noqa: E402  (engine is on sys.path via scan)

DEFAULTS = {"size": paths.C["tela_size"], "cap": paths.C["tela_cap_gb"], "vram": paths.C["tela_vram"],
            "need_gb": paths.C["tela_need_gb"], "wait_max": 43200, "no_quotes": True, "quiet_s": 120, "attempts": 3}
GPU_KINDS = ("render", "boards", "music")
KINDS = ("render", "qc", "assemble", "story", "voices", "boards", "music", "pick")
NO_WINDOW = 0x08000000
NEW_GROUP = 0x00000200

DRY_RUN = False      # server --dry-run: render jobs run fake_render.py (no GPU), quiet_s from settings still applies
_lock = threading.Lock()
_wake = threading.Event()
_jobs = []
_procs = {}          # job id -> Popen (jobs started by this server process)


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def settings():
    s = dict(DEFAULTS)
    s.update(read_json(SETTINGS, {}))
    return s


def save_settings(new):
    s = settings()
    for k, v in new.items():
        if k in DEFAULTS:
            s[k] = type(DEFAULTS[k])(v) if not isinstance(DEFAULTS[k], bool) else bool(v)
    os.makedirs(STATE, exist_ok=True)
    with open(SETTINGS, "w", encoding="utf-8") as f:
        json.dump(s, f, indent=1)
    return s


def _save():
    os.makedirs(STATE, exist_ok=True)
    tmp = JOBS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(_jobs[-300:], f, ensure_ascii=False, indent=1)
    os.replace(tmp, JOBS)


def pid_alive(pid):
    if not pid:
        return False
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return False
    code = ctypes.c_ulong()
    ok = k.GetExitCodeProcess(h, ctypes.byref(code))
    k.CloseHandle(h)
    return bool(ok) and code.value == 259  # STILL_ACTIVE


def load():
    global _jobs
    _jobs = read_json(JOBS, [])
    for j in _jobs:  # server restarted: jobs it was running keep running on their own; watch them by PID
        if j["status"] == "running" and not pid_alive(j.get("pid")):
            j["status"], j["ended"] = "unknown", now()
            j["error"] = "dashboard restarted; process gone, check the log"
        elif j["status"] == "waiting":
            j["status"] = "queued"
    _save()


# ---------------------------------------------------------------- creating jobs

def _parts_str(parts):
    return ",".join(str(int(p)) for p in parts)


def busy_parts(slug):
    """parts of <slug> that are queued or running (no take swap / prompt edit for them)"""
    out = set()
    with _lock:
        for j in _jobs:
            if j["slug"] == slug and j["kind"] == "render" and j["status"] in ("queued", "waiting", "running"):
                out.update(j["parts"])
    return out


def _lane(kind, args):
    if kind in GPU_KINDS:
        return "gpu"
    if kind == "story":
        b = args.get("backend") or paths.C.get("ai_backend") or "claude"
        model = (args.get("model") or (paths.C.get("opencode_model") if b == "opencode" else "") or "").lower()
        local = b == "ollama" or (b == "openai" and re.search(r"//(127\.0\.0\.1|localhost)", paths.C.get("openai_url") or
                                                             "http://127.0.0.1")) or \
            (b == "opencode" and model.startswith(("ollama/", "lmstudio/", "local")))
        return "gpu" if local else "ai"
    return "cpu"


def active(slug, kinds):
    with _lock:
        return [j for j in _jobs if j["slug"] == slug and j["kind"] in kinds
                and j["status"] in ("queued", "waiting", "running")]


def add(kind, slug, parts=(), tag=None, seed=None, label="", args=None):
    if kind not in KINDS:
        raise ValueError("unknown kind")
    if kind != "story" and not os.path.isfile(os.path.join(STORIES, slug, "story.py")):
        raise ValueError("unknown story")
    args = args or {}
    j = {"id": f"{int(time.time() * 1000) % 10**10:010d}", "kind": kind, "slug": slug,
         "parts": [int(p) for p in parts], "tag": tag, "seed": seed, "label": label,
         "status": "queued", "created": now(), "lane": _lane(kind, args), "args": args,
         "dry": DRY_RUN and kind == "render"}
    j["log"] = f"stories/{slug}/tela/dash_{j['id']}.log"
    with _lock:
        _jobs.append(j)
        _save()
    if kind == "render" and seed is not None and not j["dry"]:
        for n in j["parts"]:
            review.note_take(slug, n, tag, seed)
    _wake.set()
    return j


def _command(j):
    s = settings()
    py = sys.executable
    if j["kind"] == "render":
        if j["dry"]:
            return [py, "-u", os.path.join(DASH, "fake_render.py"), _parts_str(j["parts"])], ENGINE, {}
        cmd = [py, "-u", "tela_render.py", j["slug"], _parts_str(j["parts"]), "--tag", j["tag"],
               "--size", s["size"], "--cap", str(s["cap"]), "--vram", s["vram"], "--need-gb", str(s["need_gb"]),
               "--wait-max", str(s["wait_max"]), "--attempts", str(s["attempts"])]
        if s["no_quotes"]:
            cmd.append("--no-quotes")
        if j.get("seed") is not None:
            cmd += ["--seed", str(j["seed"])]
        return cmd, ENGINE, {}
    if j["kind"] == "qc":
        lo, hi = min(j["parts"]), max(j["parts"])
        return [py, "-u", "qc_grid.py", j["slug"], f"{lo}-{hi}", "--tag", j.get("tag") or "t768"], ENGINE, {}
    if j["kind"] == "assemble":
        return [py, "-u", os.path.join(DASH, "assemble_job.py"), j["slug"]], ENGINE, {}
    if j["kind"] == "story":
        req = os.path.join(STATE, f"story_{j['id']}.json")
        os.makedirs(STATE, exist_ok=True)
        with open(req, "w", encoding="utf-8") as f:
            json.dump(j.get("args") or {}, f, ensure_ascii=False, indent=1)
        return [py, "-u", os.path.join(DASH, "ai_story.py"), j["slug"], "--request", req], DASH, {}
    if j["kind"] == "voices":
        return [py, "-u", "voices.py", j["slug"]], ENGINE, {}
    if j["kind"] in ("boards", "music"):
        return [py, "-u", os.path.join(DASH, "comfy_job.py"), j["kind"], j["slug"]], ENGINE, {}
    if j["kind"] == "pick":
        picks = [f"{k}={int(v)}" for k, v in (j.get("args") or {}).get("picks", {}).items()]
        return [py, "-u", "boards.py", j["slug"], "pick", *picks], ENGINE, {}
    raise ValueError(j["kind"])


# ---------------------------------------------------------------- running

def _start(j):
    cmd, cwd, env = _command(j)
    log = os.path.join(os.path.dirname(STORIES), j["log"])
    os.makedirs(os.path.dirname(log), exist_ok=True)
    f = open(log, "a", encoding="utf-8")
    f.write(f"{now()} dashboard job {j['id']}: {' '.join(cmd)}\n")
    f.flush()
    p = subprocess.Popen(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                         env={**os.environ, "PYTHONIOENCODING": "utf-8", **env},
                         creationflags=NO_WINDOW | NEW_GROUP)
    f.close()
    _procs[j["id"]] = p
    with _lock:
        j.update(status="running", started=now(), pid=p.pid, cmd=" ".join(cmd))
        _save()


def _finished(j):
    p = _procs.get(j["id"])
    if p is not None:
        code = p.poll()
        if code is None:
            return False
        _procs.pop(j["id"], None)
    elif pid_alive(j.get("pid")):
        return False
    else:
        code = None
    prog = progress(j)
    with _lock:
        if j["status"] == "running":
            failed = prog.get("failed") or (code not in (0, None))
            j.update(status="failed" if failed else "done", ended=now(), exit=code)
            if prog.get("failed"):
                j["error"] = f"failed parts {prog['failed']}"
        _save()
    return True


def _lane_loop(lane):
    quiet_since = None
    while True:
        _wake.wait(5)
        _wake.clear()
        try:
            with _lock:
                running = [j for j in _jobs if j["lane"] == lane and j["status"] == "running"]
                queued = [j for j in _jobs if j["lane"] == lane and j["status"] in ("queued", "waiting")]
            if running:
                for j in running:
                    _finished(j)
                quiet_since = None
                continue
            if not queued:
                quiet_since = None
                continue
            j = queued[0]
            if lane == "gpu":
                quiet, why = sysinfo.gpu_quiet() if not j["dry"] else (True, "")
                if not quiet:
                    quiet_since = None
                    with _lock:
                        j.update(status="waiting", wait_reason=why)
                    continue
                quiet_since = quiet_since or time.time()
                need = settings()["quiet_s"]
                if time.time() - quiet_since < need:
                    with _lock:
                        j.update(status="waiting", wait_reason=f"GPU quiet {time.time() - quiet_since:.0f}/{need} s")
                    continue
            elif j["kind"] == "assemble" and j["slug"] in {x["slug"] for x in _jobs if x["kind"] == "render"
                                                         and x["status"] in ("running", "waiting", "queued")}:
                with _lock:
                    j.update(status="waiting", wait_reason="story still rendering")
                continue
            quiet_since = None
            j.pop("wait_reason", None)
            _start(j)
        except Exception as e:  # keep the lane alive
            print(f"[jobs:{lane}] {type(e).__name__}: {e}", flush=True)
            time.sleep(5)


def start_workers():
    load()
    for lane in ("gpu", "cpu", "ai"):
        threading.Thread(target=_lane_loop, args=(lane,), daemon=True, name=f"lane-{lane}").start()


# ---------------------------------------------------------------- control

def cancel(job_id):
    with _lock:
        j = next((x for x in _jobs if x["id"] == job_id), None)
    if not j:
        raise ValueError("no such job")
    if j["status"] in ("queued", "waiting"):
        with _lock:
            j.update(status="cancelled", ended=now())
            _save()
        return "cancelled"
    if j["status"] != "running":
        return j["status"]
    pid = j.get("pid")
    kids = sysinfo.descendants(pid) if pid else set()      # capped_run.py, tela.exe ... recorded before the kill
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(pid)], capture_output=True, creationflags=NO_WINDOW)
    time.sleep(1.5)
    left = [k for k in kids if pid_alive(k)]
    for k in left:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(k)], capture_output=True, creationflags=NO_WINDOW)
    with _lock:
        j.update(status="cancelled", ended=now(), killed=sorted(kids | {pid}))
        _save()
    _procs.pop(job_id, None)
    try:
        with open(os.path.join(os.path.dirname(STORIES), j["log"]), "a", encoding="utf-8") as f:
            f.write(f"{now()} STOPPED from the dashboard (pids {sorted(kids | {pid})})\n")
    except OSError:
        pass
    return "stopped"


def reorder(ids):
    with _lock:
        pos = {i: k for k, i in enumerate(ids)}
        waiting = [j for j in _jobs if j["status"] in ("queued", "waiting")]
        rest = [j for j in _jobs if j["status"] not in ("queued", "waiting")]
        waiting.sort(key=lambda j: pos.get(j["id"], 10**6))
        _jobs[:] = rest + waiting
        _save()


def clear_history():
    with _lock:
        _jobs[:] = [j for j in _jobs if j["status"] in ("queued", "waiting", "running")]
        _save()


PART_RE = re.compile(r"^part (\d+): (OK|FAIL) wall (\d+) s", re.M)


def progress(j):
    try:
        with open(os.path.join(os.path.dirname(STORIES), j["log"]), encoding="utf-8", errors="replace") as f:
            txt = f.read()
    except OSError:
        return {}
    done = PART_RE.findall(txt)
    ok = [int(w) for _, s, w in done if s == "OK"]
    failed = [int(n) for n, s, _ in done if s == "FAIL"]
    skipped = [int(n) for n in re.findall(r"^part (\d+): still not safe", txt, re.M)]
    total = len(j["parts"]) if j["kind"] == "render" else 0
    avg = sum(ok) / len(ok) if ok else 250.0
    fin = {int(n) for n, _, _ in done} | set(skipped)
    finished = len(fin)
    final_fail = []
    if "ALL DONE" in txt:
        m = re.search(r"FAILED parts \[([^\]]*)\]", txt)
        final_fail = [int(x) for x in m.group(1).split(",") if x.strip()] if m else []
    return {"done": finished, "total": total, "avg_s": round(avg), "failed": final_fail or None,
            "skipped": skipped, "eta_s": round(max(total - finished, 0) * avg) if total else None,
            "current": _current_part(txt, j), "finished": sorted(fin)}


def _current_part(txt, j):
    seen = {int(n) for n, _, _ in PART_RE.findall(txt)}
    for n in j["parts"]:
        if n not in seen:
            return n
    return None


def tail(job_id, lines=40):
    j = next((x for x in _jobs if x["id"] == job_id), None)
    if not j:
        return ""
    try:
        with open(os.path.join(os.path.dirname(STORIES), j["log"]), encoding="utf-8", errors="replace") as f:
            return "".join(f.readlines()[-lines:])
    except OSError:
        return ""


def listing():
    with _lock:
        jobs = [dict(j) for j in _jobs]
    for j in jobs:
        if j["status"] in ("running", "done", "failed", "cancelled") and j["kind"] == "render":
            j["progress"] = progress(j)
    return jobs


def part_states(slug):
    """{part: 'queued'|'running'} for the timeline badges"""
    out = {}
    with _lock:
        jobs = [dict(j) for j in _jobs if j["slug"] == slug and j["kind"] == "render"
                and j["status"] in ("queued", "waiting", "running")]
    for j in jobs:
        pr = progress(j) if j["status"] == "running" else {}
        cur, fin = pr.get("current"), set(pr.get("finished") or [])
        for n in j["parts"]:
            if n in fin:
                continue
            out[n] = "running" if n == cur else out.get(n, "queued")
    return out
