"""Install and check everything the kids-tales workflow needs on a Windows PC with an NVIDIA GPU.

  python setup\\setup.py doctor                       check this PC (changes nothing)
  python setup\\setup.py install --comfy-root C:\\AI\\ComfyUI_windows_portable --tela-dir C:\\AI\\tela
         [--groups tela,boards,audio] [--yes] [--verify] [--no-models] [--no-quantize] [--smoke]
  python setup\\setup.py models [--groups ...] [--verify]   only download / check the model files

What install does, in order (each step is skipped when it is already done):
  1. config.json with this PC's paths            5. ComfyUI check (you install ComfyUI portable yourself)
  2. pip install -r requirements.txt             6. model files from Hugging Face (resumable, size-checked)
  3. ffmpeg (winget Gyan.FFmpeg when missing)    7. tela quantize -> NVFP4 (RTX 50) or INT4 checkpoint
  4. tela v0.5.8 from GitHub (SHA256-checked)    8. doctor (+ a 5 s tela smoke test with --smoke)
Downloads use curl.exe (Windows 10+). The Stable Audio model is gated: accept its licence on huggingface.co and
set HF_TOKEN first. Nothing here touches the system's memory settings or other programs.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

SETUP = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(SETUP)
sys.path.insert(0, os.path.join(HOME, "engine"))
MANIFEST = json.load(open(os.path.join(SETUP, "models.json"), encoding="utf-8"))
CONFIG = os.path.join(HOME, "config.json")
NO_WINDOW = 0x08000000
GB = 1024 ** 3
FFMPEG_FILTERS = ["rubberband", "loudnorm", "ass", "subtitles", "drawtext", "amix"]
FONTS = ["comic.ttf", "comicbd.ttf", "arialbd.ttf"]
MIN_COMFY = (0, 37, 0)

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def say(tag, msg):
    print(f"[{tag:>4}] {msg}", flush=True)


def ask(q, yes):
    if yes:
        return True
    try:
        return input(f"{q} [y/N] ").strip().lower() in ("y", "yes")
    except EOFError:
        return False


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          creationflags=NO_WINDOW, **kw)


def paths_mod():
    import importlib
    import paths
    return importlib.reload(paths)


# ---------------------------------------------------------------- config

def write_config(comfy_root=None, tela_dir=None, **extra):
    cfg = json.load(open(CONFIG, encoding="utf-8")) if os.path.exists(CONFIG) else \
        json.load(open(os.path.join(HOME, "config.example.json"), encoding="utf-8"))
    cfg["_note"] = "This PC's paths, written by setup/setup.py (git-ignored)."
    if comfy_root:
        cfg["comfy_root"] = os.path.abspath(comfy_root)
    if tela_dir:
        cfg["tela_dir"] = os.path.abspath(tela_dir)
    cfg.update({k: v for k, v in extra.items() if v is not None})
    with open(CONFIG, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)
    say("ok", f"config.json: comfy_root={cfg['comfy_root']}  tela_dir={cfg['tela_dir']}")
    return paths_mod()


def dest_dir(P, dest):
    root, _, sub = dest.partition("/")
    base = {"tela_models": P.TELA_MODELS, "h3_vae_root": P.H3_VAE_ROOT,
            "comfy_models": os.path.join(P.COMFY, "models")}[root]
    return os.path.join(base, *sub.split("/")) if sub else base


def model_path(P, f):
    return os.path.join(dest_dir(P, f["dest"]), f["name"])


# ---------------------------------------------------------------- checks

def gpu_info():
    r = run(["nvidia-smi", "--query-gpu=name,compute_cap,memory.total,driver_version", "--format=csv,noheader"])
    if r.returncode:
        return None
    name, cc, mem, drv = [x.strip() for x in r.stdout.splitlines()[0].split(",")]
    head = run(["nvidia-smi"]).stdout
    m = re.search(r"CUDA (?:UMD )?Version:\s*([\d.]+)", head)
    return {"name": name, "cc": float(cc), "vram": mem, "driver": drv, "cuda": m.group(1) if m else "?"}


def commit_info():
    r = run(["powershell", "-NoProfile", "-Command",
             "$o=Get-CimInstance Win32_OperatingSystem; \"$($o.TotalVirtualMemorySize) $($o.FreeVirtualMemory) "
             "$($o.TotalVisibleMemorySize)\""])
    try:
        t, f, ram = [int(x) / 1024 / 1024 for x in r.stdout.split()]
        return t, f, ram
    except ValueError:
        return None


def ffmpeg_status():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        return None, FFMPEG_FILTERS
    out = run(["ffmpeg", "-hide_banner", "-filters"]).stdout
    have = {l.split()[1] for l in out.splitlines() if len(l.split()) > 2}
    ver = run(["ffmpeg", "-version"]).stdout.splitlines()[0]
    return ver, [f for f in FFMPEG_FILTERS if f not in have]


def comfy_version(P):
    f = os.path.join(P.COMFY, "comfyui_version.py")
    try:
        m = re.search(r"__version__\s*=\s*['\"]([\d.]+)", open(f, encoding="utf-8").read())
        return tuple(int(x) for x in m.group(1).split("."))
    except (OSError, AttributeError, ValueError):
        return None


def doctor(groups=("tela", "boards", "audio"), verify=False):
    P = paths_mod()
    bad = 0

    def res(ok, tag_ok, msg, hint=""):
        nonlocal bad
        if not ok:
            bad += 1
        say("ok" if ok else tag_ok, msg + (f"\n       -> {hint}" if hint and not ok else ""))

    print(f"\nkids-tales doctor  ({HOME})")
    res(os.path.exists(CONFIG), "MISS", "config.json", "python setup\\setup.py install --comfy-root ... --tela-dir ...")
    res(sys.version_info >= (3, 11), "MISS", f"Python {sys.version.split()[0]} ({sys.executable})", "install Python 3.11+")
    for mod, pkg in (("edge_tts", "edge-tts"), ("PIL", "Pillow")):
        try:
            __import__(mod)
            res(True, "", f"python package {pkg}")
        except ImportError:
            res(False, "MISS", f"python package {pkg}", "python -m pip install -r requirements.txt")
    ver, missing = ffmpeg_status()
    res(ver is not None and not missing, "MISS", f"ffmpeg: {ver or 'not on PATH'}" +
        (f" (missing filters: {', '.join(missing)})" if ver and missing else ""),
        "winget install -e --id Gyan.FFmpeg   (the 'full' build has rubberband + libass)")
    fdir = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
    miss = [f for f in FONTS if not os.path.exists(os.path.join(fdir, f))]
    res(not miss, "MISS", "fonts Comic Sans MS + Arial Bold" + (f" (missing {miss})" if miss else ""))
    g = gpu_info()
    if g:
        res(g["cc"] >= 8.0, "WARN", f"GPU {g['name']} (sm_{int(g['cc'] * 10)}), {g['vram']}, driver {g['driver']}, CUDA {g['cuda']}",
            "tela needs an RTX 30-series or newer; this workflow was made on an RTX 5060 Ti 16 GB")
        if g["cc"] < 12.0:
            say("note", "not an RTX 50-series card: NVFP4 is not available, setup builds an INT4 checkpoint (untested by us)")
    else:
        res(False, "MISS", "NVIDIA GPU (nvidia-smi)", "install the NVIDIA driver")
    c = commit_info()
    if c:
        t, f, ram = c
        res(ram >= 30, "WARN", f"RAM {ram:.1f} GB, Windows commit limit {t:.1f} GB, free {f:.1f} GB",
            "32 GB RAM or more; one tela part peaks at ~21 GB committed")
        if f < P.C["tela_need_gb"]:
            say("note", f"commit free {f:.1f} GB < tela_need_gb {P.C['tela_need_gb']} -> tela_render waits; close apps or grow the page file")
    tv = run([P.TELA_EXE, "--version"]).stdout.strip() if os.path.exists(P.TELA_EXE) else ""
    res(bool(tv), "MISS", f"tela: {tv or P.TELA_EXE + ' not found'}", "python setup\\setup.py install ...")
    res(os.path.exists(P.CAPPED), "MISS", "tools/capped_run.py (memory cap + watchdog)")
    cv = comfy_version(P)
    need_comfy = "boards" in groups or "audio" in groups
    if need_comfy:
        res(cv is not None and cv >= MIN_COMFY and os.path.exists(P.COMFY_PYTHON), "MISS",
            f"ComfyUI {'.'.join(map(str, cv)) if cv else 'not found'} at {P.COMFY_ROOT}",
            "ComfyUI_windows_portable_nvidia.7z from github.com/comfyanonymous/ComfyUI/releases (0.37+), "
            "then set comfy_root in config.json")
    for f in MANIFEST["files"]:
        if f["group"] not in groups:
            continue
        p = model_path(P, f)
        if f["dest"].endswith("/source") and os.path.exists(P.TELA_CKPT):
            say("ok", f"{f['name']}: not needed any more (checkpoint already built)")
            continue
        have = os.path.getsize(p) if os.path.exists(p) else None
        ok = have == f["size"]
        if ok and verify:
            ok = sha256(p) == f["sha256"]
        res(ok, "MISS", f"[{f['group']}] {f['name']}  " + (f"{have / GB:.2f} GB" if have else "missing") +
            ("" if have in (None, f["size"]) else f" (expected {f['size'] / GB:.2f} GB)"), f"setup.py models (to {p})")
    be = P.C.get("ai_backend") or "claude"
    try:
        sys.path.insert(0, os.path.join(HOME, "dashboard"))
        import ai_story
        where = {"claude": ai_story.find_claude(), "opencode": P.C.get("opencode_exe") or shutil.which("opencode"),
                 "ollama": P.C.get("ollama_url"), "openai": P.C.get("openai_url")}.get(be)
    except Exception as e:  # noqa: BLE001
        where = None
    ok = bool(where)
    if ok and be == "ollama":
        ok = run(["curl.exe", "-s", "-m", "3", (where or "") + "/api/tags"]).returncode == 0
    if ok and be == "claude" and verify:   # one tiny request: is this Claude Code signed in?
        try:
            ai_story.ask_claude("Reply with the single word OK.", "")
        except Exception as e:  # noqa: BLE001
            ok, where = False, f"{where} -> {str(e).splitlines()[0][:120]}"
    elif ok and be == "claude":
        say("note", "Claude Code sign-in is not checked here: doctor --verify sends one tiny test request")
    res(ok, "WARN", f"AI for new scripts (dashboard): {be} {where or 'not found'}",
        "only needed for the dashboard's 'New story' button; set ai_backend / claude_exe / ollama_url in config.json")
    if "tela" in groups:
        res(os.path.exists(P.TELA_CKPT), "MISS", f"tela checkpoint {os.path.basename(P.TELA_CKPT)}",
            "setup.py install builds it with 'tela quantize'")
    print(f"\n{'everything is in place' if not bad else str(bad) + ' item(s) to fix'}\n")
    return bad


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(16 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- install steps

def step_pip():
    r = subprocess.run([sys.executable, "-m", "pip", "install", "-r", os.path.join(HOME, "requirements.txt")])
    say("ok" if r.returncode == 0 else "FAIL", "pip install -r requirements.txt")


def step_ffmpeg(yes):
    ver, missing = ffmpeg_status()
    if ver and not missing:
        say("ok", f"ffmpeg present: {ver}")
        return
    if not shutil.which("winget"):
        say("MISS", "ffmpeg: install a 'full' build (gyan.dev) and put it on PATH")
        return
    if ask("ffmpeg (full build) is missing or lacks filters. Install it with winget (Gyan.FFmpeg)?", yes):
        subprocess.run(["winget", "install", "-e", "--id", "Gyan.FFmpeg", "--accept-package-agreements",
                        "--accept-source-agreements"])
        say("note", "open a NEW terminal so PATH picks up ffmpeg, then run doctor again")


def curl_get(url, dst, token=None):
    """resumable download to dst (via dst.part)"""
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    part = dst + ".part"
    cmd = ["curl.exe", "-L", "--fail", "--retry", "10", "--retry-delay", "5", "-C", "-", "-o", part, url]
    if token:
        cmd[1:1] = ["-H", f"Authorization: Bearer {token}"]
    r = subprocess.run(cmd)
    if r.returncode not in (0, 33):   # 33 = range not satisfiable (already complete)
        raise RuntimeError(f"download failed ({r.returncode}): {url}")
    os.replace(part, dst)
    return dst


def step_tela(P, yes):
    if os.path.exists(P.TELA_EXE):
        say("ok", f"tela present: {run([P.TELA_EXE, '--version']).stdout.strip()}")
        return
    t = MANIFEST["tela"]
    g = gpu_info() or {"cuda": "0"}
    # the cu134 build runs on this project's PC with a CUDA 13.3 driver; CUDA 12.x drivers need the cu128 build
    cuda = tuple(int(x) for x in re.findall(r"\d+", g["cuda"])[:2]) or (0, 0)
    asset = t["asset_cu134"] if cuda >= (13, 0) else t["asset_cu128"]
    base = f"https://github.com/{t['repo']}/releases/download/{t['version']}/"
    if not ask(f"Download tela {t['version']} ({asset}, ~0.5-0.6 GB) to {P.TELA_DIR}?", yes):
        return
    dl = os.path.join(SETUP, "downloads")
    z = curl_get(base + asset, os.path.join(dl, asset))
    sums = curl_get(base + "SHA256SUMS.txt", os.path.join(dl, f"SHA256SUMS-{t['version']}.txt"))
    want = next((l.split()[0] for l in open(sums, encoding="utf-8") if l.strip().endswith(asset)), None)
    got = sha256(z)
    if want != got:
        raise RuntimeError(f"SHA256 mismatch for {asset}: {got} != {want}")
    say("ok", f"{asset} SHA256 matches the release")
    tmp = tempfile.mkdtemp(prefix="tela_", dir=dl)
    zipfile.ZipFile(z).extractall(tmp)
    top = next((r for r, d, f in os.walk(tmp) if "tela.exe" in f), None)
    if not top:
        raise RuntimeError("tela.exe not found in the zip")
    src = os.path.dirname(top) if os.path.basename(top).lower() == "bin" else top
    os.makedirs(P.TELA_DIR, exist_ok=True)
    for name in os.listdir(src):
        shutil.move(os.path.join(src, name), os.path.join(P.TELA_DIR, name))
    shutil.rmtree(tmp, ignore_errors=True)
    say("ok" if os.path.exists(P.TELA_EXE) else "FAIL", f"tela installed in {P.TELA_DIR}")
    say("note", "Windows Smart App Control / antivirus may ask about the unsigned tela.exe the first time it runs")


def step_comfy(P):
    cv = comfy_version(P)
    if cv and cv >= MIN_COMFY and os.path.exists(P.COMFY_PYTHON):
        say("ok", f"ComfyUI {'.'.join(map(str, cv))} at {P.COMFY_ROOT}")
    else:
        say("MISS", f"ComfyUI portable not found (or older than 0.37) at {P.COMFY_ROOT}.\n"
                    "       Download ComfyUI_windows_portable_nvidia.7z from github.com/comfyanonymous/ComfyUI/releases,\n"
                    "       extract it, then run install again with --comfy-root <that folder>. No custom nodes are needed\n"
                    "       for boards, ambience and music (all core nodes).")


def step_models(P, groups, verify, yes):
    files = [f for f in MANIFEST["files"] if f["group"] in groups]
    todo = []
    for f in files:
        p = model_path(P, f)
        if f["dest"].endswith("/source") and os.path.exists(P.TELA_CKPT):
            continue
        if os.path.exists(p) and os.path.getsize(p) == f["size"]:
            continue
        todo.append(f)
    if not todo:
        say("ok", f"all model files present ({', '.join(groups)})")
    else:
        total = sum(f["size"] - (os.path.getsize(model_path(P, f) + ".part") if os.path.exists(model_path(P, f) + ".part") else 0)
                    for f in todo)
        print("\n".join(f"   {f['size'] / GB:6.2f} GB  {f['name']}  ->  {dest_dir(P, f['dest'])}" for f in todo))
        if ask(f"Download {len(todo)} file(s), about {total / GB:.1f} GB?", yes):
            token = os.environ.get("HF_TOKEN")
            for f in todo:
                if f["gated"] and not token:
                    say("SKIP", f"{f['name']} is gated: accept the licence at https://huggingface.co/{f['repo']} "
                                "and set HF_TOKEN, then run again")
                    continue
                url = f"https://huggingface.co/{f['repo']}/resolve/main/{f['path']}"
                say("get", f"{f['name']} ({f['size'] / GB:.2f} GB)")
                curl_get(url, model_path(P, f), token if f["gated"] else None)
    if verify:
        for f in files:
            p = model_path(P, f)
            if os.path.exists(p):
                ok = sha256(p) == f["sha256"]
                say("ok" if ok else "FAIL", f"SHA256 {f['name']}")


def step_quantize(P, yes):
    if os.path.exists(P.TELA_CKPT):
        say("ok", f"tela checkpoint present: {P.TELA_CKPT}")
        return
    src = {os.path.basename(f["path"]): model_path(P, f) for f in MANIFEST["files"] if f["dest"].endswith("/source")}
    ckpt = src["Minimax-h3_Singularity_ref2va_v2_pruned_int8.safetensors"]
    lora = src["minimax_h3_DMAD_4step_full_lora_avg_rank_39_bf16.safetensors"]
    if not (os.path.exists(ckpt) and os.path.exists(lora) and os.path.exists(P.TELA_EXE)):
        say("SKIP", "quantize: tela or the source checkpoint / LoRA is missing")
        return
    g = gpu_info() or {"cc": 0}
    fmt = "nvfp4" if g["cc"] >= 12.0 else "int4"
    out = P.TELA_CKPT
    if fmt == "int4":
        out = os.path.join(P.TELA_MODELS, "diffusion_models", MANIFEST["quantize"]["out_int4"])
    if not ask(f"Build the {fmt.upper()} checkpoint with tela quantize (~1-2 min on an RTX 5060 Ti, ~3 GB RAM)?", yes):
        return
    os.makedirs(os.path.dirname(out), exist_ok=True)
    env = dict(os.environ, TELA_MODELS=P.TELA_MODELS, COMFYUI_MODELS=P.H3_VAE_ROOT)
    r = subprocess.run([P.TELA_EXE, "quantize", "--in", ckpt, "-o", out, "--format", fmt, "--lora", lora,
                        "--models", P.TELA_MODELS], env=env)
    if r.returncode == 0 and os.path.exists(out):
        say("ok", f"built {out}")
        if fmt == "int4":
            write_config(tela_checkpoint=out)
        say("note", f"you may now delete the source files in {os.path.dirname(ckpt)} (~21 GB)")
    else:
        say("FAIL", f"tela quantize exited {r.returncode}")


def step_smoke(P):
    say("run", "5 s tela smoke test at 864x480 (tools/run_nvfp4_test.ps1), ~1-2 min")
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                    os.path.join(HOME, "tools", "run_nvfp4_test.ps1"), "-Name", "setup_smoke"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["doctor", "install", "models"], nargs="?", default="doctor")
    ap.add_argument("--comfy-root")
    ap.add_argument("--tela-dir")
    ap.add_argument("--groups", default="tela,boards,audio", help="model groups: tela, boards, audio")
    ap.add_argument("--yes", action="store_true", help="answer yes to every download / install question")
    ap.add_argument("--verify", action="store_true", help="also check SHA256 of every model file (slow)")
    ap.add_argument("--no-models", action="store_true")
    ap.add_argument("--no-quantize", action="store_true")
    ap.add_argument("--smoke", action="store_true", help="render a 5 s test clip with tela at the end")
    a = ap.parse_args()
    groups = tuple(g.strip() for g in a.groups.split(",") if g.strip())
    if a.cmd == "doctor":
        sys.exit(1 if doctor(groups, a.verify) else 0)
    P = write_config(a.comfy_root, a.tela_dir) if (a.cmd == "install" or a.comfy_root or a.tela_dir) else paths_mod()
    if a.cmd == "models":
        step_models(P, groups, a.verify, a.yes)
        sys.exit(1 if doctor(groups) else 0)
    step_pip()
    step_ffmpeg(a.yes)
    if "tela" in groups:
        step_tela(P, a.yes)
    if "boards" in groups or "audio" in groups:
        step_comfy(P)
    if not a.no_models:
        step_models(P, groups, a.verify, a.yes)
    if "tela" in groups and not a.no_quantize:
        step_quantize(P, a.yes)
    bad = doctor(groups)
    if a.smoke and not bad:
        step_smoke(P)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
