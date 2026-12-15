"""Kids Tales shared bits: story loader, paths, ComfyUI client.

Every story lives in kids-tales/stories/<slug>/story.py (characters, voices, lines, parts, sound). Engine
scripts take the slug as their first argument, e.g.  python render.py tortoise-hare stage1 all
"""
import importlib.util
import json
import os
import subprocess
import time
import urllib.request
import uuid

import paths

ENGINE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(ENGINE)
COMFY = paths.COMFY
OUTPUT = os.path.join(COMFY, "output")
SERVER = paths.COMFY_SERVER
TEMPLATES = os.path.join(ENGINE, "comfy_templates")   # LongMai Stage 1/2 API graphs (old render.py path, ep. 2)   # API prompts exported from the Cartoon Kids preset
LATENTS = os.path.join(OUTPUT, "LongMai", "stage1_latent")
SECONDS = 8

# narrator + look shared by every episode (the series' recognisable voice)
NARRATOR = ("en-GB-SoniaNeural", "-22%", "+0Hz", "anull")
STYLE_H3 = ("3D animated feature-film style, stylized cartoon characters with big expressive eyes and soft rounded "
            "shapes, bright cheerful colours, soft cinematic lighting, high-quality CGI render")
STYLE_BOARD = ("3D animated feature-film character design, stylized cartoon, big expressive eyes, soft rounded shapes, "
               "high-quality CGI render, soft even studio lighting, full body visible from head to feet, front view, "
               "standing in the centre, plain soft light-grey background, only this one character in the picture, "
               "no text, no letters, no logo")


def load(slug):
    path = os.path.join(HOME, "stories", slug, "story.py")
    if not os.path.exists(path):
        raise SystemExit(f"no story file: {path}")
    spec = importlib.util.spec_from_file_location("story_" + slug.replace("-", "_"), path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.SLUG, m.ROOT = slug, os.path.dirname(path)
    m.VOICES = {"N": NARRATOR, **m.VOICES}
    # per-part edits saved from the dashboard (stories/<slug>/overrides.json: {"12": {"shot": ..., "seed": 5012}})
    ov = os.path.join(m.ROOT, "overrides.json")
    if os.path.exists(ov) and hasattr(m, "PARTS"):
        with open(ov, encoding="utf-8") as f:
            for n, fields in json.load(f).items():
                if int(n) in m.PARTS:
                    m.PARTS[int(n)].update({k: v for k, v in fields.items()
                                            if k in ("shot", "summary", "retention", "seed", "sound")})
    return m


def api(path, data=None, timeout=120):
    req = urllib.request.Request(SERVER + path, data=None if data is None else json.dumps(data).encode(),
                                 headers={"Content-Type": "application/json"})
    body = urllib.request.urlopen(req, timeout=timeout).read()
    return json.loads(body) if body.strip() else {}  # /free answers with an empty body


def run(graph, label):
    """queue a graph, wait for it (the server stalls while big models load), return its outputs"""
    pid = api("/prompt", {"prompt": graph, "client_id": str(uuid.uuid4())})["prompt_id"]
    t0, refused = time.time(), 0
    while True:
        time.sleep(5)
        try:
            h = api(f"/history/{pid}", timeout=30)
            refused = 0
        except OSError as e:
            # a stalled server (loading big models) times out; a dead one refuses the connection at once
            if isinstance(getattr(e, "reason", e), ConnectionRefusedError):
                refused += 1
                if refused >= 12:
                    raise RuntimeError(f"{label}: ComfyUI is gone (connection refused for 1 min)")
            continue
        if pid in h and h[pid].get("status", {}).get("status_str"):
            st = h[pid]["status"]
            if st["status_str"] != "success":
                err = [m for m in st["messages"] if m[0] == "execution_error"]
                raise RuntimeError(f"{label}: {json.dumps(err)[:1500]}")
            print(f"{label}: done in {time.time() - t0:.0f}s", flush=True)
            return h[pid]["outputs"]


def alive():
    try:
        api("/system_stats", timeout=5)
        return True
    except Exception:
        return False


# custom node packs the LongMai V3.3.1 graph needs (lean restarts skip FluxTrainer etc.: a full start takes ~10 min
# from the USB drive, a lean one ~1-2 min)
LEAN_NODES = ["ComfyUI-KJNodes", "ComfyUI-Pixaroma", "ComfyUI-Easy-Use", "rgthree-comfy",
              "ComfyUI-Fantastic-MiniMaxH3-PromptBuilder", "ComfyUI-H3-Prompt-IDE", "comfyui-minimax-h3-audio-T8",
              "Comfyui_Minimax_h3_latent_Upscaler", "H3-Optimizations", "ComfyUI-Frame-Interpolation",
              "LongMai-MiniMax-Studio", "ComfyUI-H3-Motion-Context-MultiRef"]


def restart_comfy(wait=900, lean=True, fast_disk=True):
    """Fresh ComfyUI process (only the one running ComfyUI\\main.py), started minimised with the LongMai flags.
    Stage 2 with ⚡ off on 32 GB RAM ran Windows out of commit memory (Resource-Exhaustion 2004, access violation in
    the VAE decode) even after /free, so every Stage 2 part gets a clean process. lean=False = the normal full start."""
    flags = ["--reserve-vram", "2"]
    if fast_disk:  # weights stream from the E: NVMe instead of pinned RAM: the 20 GB H3 model no longer
        flags += ["--fast-disk"]  # counts against Windows commit (part 9 crashed at 36.6 GB without it)
    if lean:
        flags += ["--disable-assets", "--disable-all-custom-nodes", "--whitelist-custom-nodes", *LEAN_NODES]
    custom = paths.C["comfy_launcher"]   # this PC: ComfyUI's own run_logged.ps1 (takes the flags only)
    launch = ([custom] if custom else [os.path.join(paths.HOME, "tools", "comfy_start.ps1"), "-Root", paths.COMFY_ROOT])
    arglist = ",".join(f"'{a}'" for a in ["-NoProfile", "-ExecutionPolicy", "Bypass", "-File", *launch, *flags])
    ps = ("$p = Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -like "
          "'*ComfyUI\\main.py*' }; $p | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }; Start-Sleep 4; "
          f"Start-Process powershell -WindowStyle Minimized -WorkingDirectory '{paths.COMFY_ROOT}' "
          f"-ArgumentList {arglist}")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    t0 = time.time()
    time.sleep(10)
    while not alive():
        if time.time() - t0 > wait:
            raise RuntimeError("ComfyUI did not come back up")
        time.sleep(5)
    print(f"ComfyUI restarted in {time.time() - t0:.0f}s", flush=True)


def free():
    api("/free", {"unload_models": True, "free_memory": True}, timeout=120)
    time.sleep(6)


def ff(args):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"ffmpeg failed: {' '.join(args)[:400]}\n{r.stderr[-1500:]}")


_DUR = {}


def wav_dur(S, wav):
    p = os.path.join(S.ROOT, "audio", "lines", wav)
    if p not in _DUR:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                           capture_output=True, text=True, check=True)
        _DUR[p] = float(r.stdout.strip())
    return _DUR[p]


def cues(S, n):
    """[(start, wav, end)] for part n. A cue is either (start, wav) or just a wav name: names are placed one after
    another from p['lead'] (default 0.5 s) with p['gap'] (default 0.45 s) between lines."""
    p = S.PARTS[n]
    out, t = [], p.get("lead", 0.5)
    for c in p.get("cues", []):
        at, w = (c[0], c[1]) if isinstance(c, (list, tuple)) else (t, c)
        end = at + wav_dur(S, w)
        out.append((round(at, 2), w, round(end, 2)))
        t = end + p.get("gap", 0.45)
    return out


def shot_text(S, n):
    """the part's shot text with {c1}, {c2}... replaced by the cue times, e.g. '0.5-2.2s'"""
    times = {f"c{i + 1}": f"{a:.1f}-{e:.1f}s" for i, (a, _, e) in enumerate(cues(S, n))}
    return S.PARTS[n]["shot"].format(**times) if times else S.PARTS[n]["shot"]


def narr_at(S, part):
    return getattr(S, "NARR_AT", {}).get(part, 0.8)


def line_files(S):
    """[(part, who, text, wav_name)] in story order"""
    out, count = [], {}
    for part, who, text in S.LINES:
        count[part] = count.get(part, 0) + 1
        out.append((part, who, text, f"p{part:02d}_{count[part]}_{who.lower()}.wav"))
    return out
