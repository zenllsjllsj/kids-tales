"""Machine status for the dashboard top bar and the GPU queue gate (cached 5 s).

commit free (the number tela_render's gate uses), RAM, nvidia-smi VRAM, and who holds the GPU: tela.exe (project and
part read from its -o path), ComfyUI, and the known GPU scripts of every project on this PC.
"""
import json
import os
import re
import sys
import subprocess
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PS1 = os.path.join(HERE, "sysinfo.ps1")
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "engine"))
import paths  # noqa: E402

TELA_EXE = paths.TELA_EXE
NO_WINDOW = 0x08000000
# python scripts that use the GPU (kids-tales, vertical-drama, gag-shorts and friends); see tools/examples/gg_probe.sh
GPU_SCRIPTS = ["tela_render", "boards.py", "audio_gen.py", "gag_tela.py", "heroes.py", "gpu_prep.py", "nugget_ref.py",
               "after_jack.py"]

_lock = threading.Lock()
_cache = {"t": 0, "data": None}


def _project_of(path):
    p = path.replace("/", "\\").lower()
    for key, name in (("\\kids-tales\\", "kids-tales"), ("\\vertical-drama\\", "vertical-drama"),
                      ("\\gag-shorts\\", "gag-shorts"), ("\\kids-pages\\", "kids-pages")):
        if key in p:
            return name
    return "other"


def _kids_slugs():
    d = os.path.join(os.path.dirname(HERE), "stories")
    try:
        return [x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x))]
    except OSError:
        return []


def _tela_target(cmd):
    m = re.search(r'-o\s+"?([^"]+?\.mp4)', cmd or "")
    if not m:
        return {}
    out = m.group(1)
    res = {"out": out, "project": _project_of(out)}
    m2 = re.search(r"stories[\\/]([^\\/]+)[\\/]tela[\\/]p(\d+)_([A-Za-z0-9]+)\.mp4", out)
    if m2:
        res.update(slug=m2.group(1), part=int(m2.group(2)), tag=m2.group(3))
    return res


def _nvidia():
    try:
        r = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,memory.total,utilization.gpu,name",
                            "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=10,
                           creationflags=NO_WINDOW)
        used, total, util, name = [x.strip() for x in r.stdout.strip().splitlines()[0].split(",")]
        return {"vram_used_gb": round(int(used) / 1024, 1), "vram_total_gb": round(int(total) / 1024, 1),
                "gpu_util": int(util), "gpu_name": name, "gpu_ok": True}
    except Exception as e:  # "GPU is lost" etc.
        return {"gpu_ok": False, "gpu_error": str(e)[:200]}


def _snapshot():
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", PS1],
                           capture_output=True, text=True, timeout=30, creationflags=NO_WINDOW)
        raw = json.loads(r.stdout)
    except Exception as e:
        return {"error": f"sysinfo: {e}", "procs": []}
    procs = raw.get("procs") or []
    if isinstance(procs, dict):
        procs = [procs]
    me = os.getpid()
    tela = [{"pid": p["pid"], "ppid": p["ppid"], **_tela_target(p.get("cmd"))}
            for p in procs if p["name"].lower() == "tela.exe"]
    comfy = [p["pid"] for p in procs if p["name"].lower().startswith("python")
             and "comfyui" in (p.get("cmd") or "").lower() and "main.py" in (p.get("cmd") or "").lower()]
    scripts = []
    for p in procs:
        cmd = p.get("cmd") or ""
        if p["pid"] == me or not p["name"].lower().startswith("python"):
            continue
        for s in GPU_SCRIPTS:
            if s in cmd and "dashboard" not in cmd.lower():
                proj = _project_of(cmd)
                if proj == "other" and s in ("tela_render", "boards.py", "audio_gen.py", "render.py") and \
                        any(re.search(r"\b" + re.escape(k) + r"\b", cmd) for k in _kids_slugs()):
                    proj = "kids-tales"
                scripts.append({"pid": p["pid"], "ppid": p["ppid"], "script": s, "project": proj, "cmd": cmd[:400],
                                "start": p.get("start") or 0})
                break
    gb = 1024 * 1024
    return {
        "commit_free_gb": round(int(raw.get("commit_free_kb") or 0) / gb, 1),
        "commit_total_gb": round(int(raw.get("commit_total_kb") or 0) / gb, 1),
        "ram_used_gb": round((int(raw.get("ram_total_kb") or 0) - int(raw.get("ram_free_kb") or 0)) / gb, 1),
        "ram_total_gb": round(int(raw.get("ram_total_kb") or 0) / gb, 1),
        "tela": tela, "comfy": comfy, "scripts": scripts, "procs": procs,
        "tela_installed": os.path.exists(TELA_EXE),
        **_nvidia(),
    }


def get(max_age=5.0):
    with _lock:
        if _cache["data"] is None or time.time() - _cache["t"] > max_age:
            _cache["data"] = _snapshot()
            _cache["t"] = time.time()
        return _cache["data"]


def gpu_quiet(own_pids=()):
    """True when nothing uses the GPU: no tela.exe, no ComfyUI, no GPU script (other than our own job)"""
    s = get(max_age=2.0)
    if s.get("error"):
        return False, s["error"]
    own = set(own_pids)
    if s["tela"]:
        t = s["tela"][0]
        return False, f"tela: {t.get('project', '?')} {t.get('slug', '')} p{t.get('part', '?')}"
    if s["comfy"]:
        return False, "ComfyUI"
    busy = [x for x in s["scripts"] if x["pid"] not in own]
    if busy:
        return False, f"{busy[0]['project']}: {busy[0]['script']}"
    return True, ""


def descendants(pid):
    """every process under pid (by parent id) from a fresh snapshot"""
    procs = get(max_age=0)["procs"]
    kids, todo = set(), [pid]
    while todo:
        cur = todo.pop()
        for p in procs:
            if p["ppid"] == cur and p["pid"] not in kids:
                kids.add(p["pid"])
                todo.append(p["pid"])
    return kids


def _render_args(cmd):
    """slug, part list, tag and size of a `tela_render.py <slug> <parts> --tag ...` command line"""
    m = re.search(r"tela_render(?:\.py)?\s+(\S+)\s+([\d,\-]+)", cmd or "")
    if not m:
        return None
    parts = []
    for chunk in m.group(2).split(","):
        a, _, b = chunk.partition("-")
        if a.isdigit():
            parts += list(range(int(a), int(b) + 1)) if b.isdigit() else [int(a)]
    opt = lambda k, d: (re.search(r"--" + k + r"\s+(\S+)", cmd) or [None, d])[1]
    return {"slug": m.group(1), "parts": parts, "tag": opt("tag", "t768"), "size": opt("size", ""),
            "need_gb": float(opt("need-gb", paths.C["tela_need_gb"]))}


def outside_renders(own_pids=()):
    """kids-tales tela_render runs started outside the dashboard (from chat or a terminal), with progress read
    from the take files: a part is done when tela/pNN_<tag>.mp4 was written after the script started."""
    s = get()
    own = set(own_pids)
    out = []
    root = os.path.join(os.path.dirname(HERE), "stories")
    for x in s.get("scripts", []):
        if x["script"] != "tela_render" or x["pid"] in own or x["ppid"] in own:
            continue
        a = _render_args(x["cmd"])
        if not a:
            continue
        tdir = os.path.join(root, a["slug"], "tela")
        done, fails = [], []
        for n in a["parts"]:
            mp4 = os.path.join(tdir, f"p{n:02d}_{a['tag']}.mp4")
            if os.path.exists(mp4) and os.path.getmtime(mp4) >= x["start"] - 5:
                done.append(n)
        cur = next((t for t in s.get("tela", []) if t.get("slug") == a["slug"] and t.get("tag") == a["tag"]), None)
        walls = []
        for n in done:
            try:
                txt = open(os.path.join(tdir, f"p{n:02d}_{a['tag']}.log"), encoding="utf-8", errors="replace").read()
                w = re.findall(r"total=\s*([\d.]+)\s*s", txt)
                if w:
                    walls.append(float(w[-1]))
            except OSError:
                pass
        if cur:
            state = "rendering"
        elif s.get("comfy"):
            state = "wait_comfy"
        elif s.get("commit_free_gb", 99) < a["need_gb"]:
            state = "wait_commit"
        else:
            state = "between"
        left = len(a["parts"]) - len(done)
        avg = round(sum(walls) / len(walls)) if walls else None
        log = None
        if cur:
            lp = os.path.join(tdir, f"p{cur['part']:02d}_{a['tag']}.log")
            try:
                with open(lp, encoding="utf-8", errors="replace") as f:
                    log = "".join(f.readlines()[-12:])
            except OSError:
                pass
        out.append({**a, "pid": x["pid"], "started": x["start"], "done": done, "current": cur["part"] if cur else None,
                    "state": state, "commit_free_gb": s.get("commit_free_gb"), "avg_s": avg,
                    "eta_s": avg * left if avg else None, "log": log, "fails": fails})
    return out


def public():
    s = dict(get())
    s.pop("procs", None)
    return s
