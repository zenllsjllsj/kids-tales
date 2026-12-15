"""Render kids-tales parts with tela (sfumato-ai/tela, E:\\tela) instead of ComfyUI / LongMai.

  python tela_render.py <slug> <n | 1,2,3 | all> [--size 864x480] [--seed N] [--tag t1] [--vram 10gb] [--cap 20]

Same inputs as render.py Stage 1: prompt(), the picked boards as <Picture 1..N> in PARTS[n]["who"] order, and the
timed dialogue track as <Audio 1> (one track -> tela forces it verbatim, like LongMai's Force Audio).
Model: Singularity v2 int8 + DMAD 4-step LoRA baked to NVFP4 (tela quantize), er_sde 6 steps, cfg 1.
Output: stories/<slug>/tela/pNN_<tag>.mp4 + qc/pNN_<tag>.jpg.
tela runs inside a Windows Job Object memory cap (E:\\tela\\test\\capped_run.py): the user's live MT5 terminals share
this PC's commit limit. The int4 text encoder is mmap-streamed (no commit); never use the Comfy nvfp4_awq one here.
"""
import argparse
import os
import re
import subprocess
import time

import kt
import paths
import render

TELA = paths.TELA_EXE            # paths come from kids-tales/config.json (engine/paths.py)
CKPT = paths.TELA_CKPT
TE = paths.TELA_TE
CAPPED = paths.CAPPED            # tools/capped_run.py (same file as the old E:\tela\test copy)
FPS = 24


def frames_for(seconds):
    """H3 frame counts are 17k+5 at 24 fps; 8 s -> 192"""
    k = max(1, round((seconds * FPS - 5) / 17))
    return 17 * k + 5


def render_part(S, n, size, seed, tag, vram, cap, no_quotes=False):
    p = S.PARTS[n]
    d = os.path.join(S.ROOT, "tela")
    os.makedirs(d, exist_ok=True)
    stem = os.path.join(d, f"p{n:02d}_{tag}")
    text = render.prompt(S, n)
    if no_quotes and p.get("cues"):
        # --no-quotes: H3 can only burn in subtitles it can read; the forced voice track still carries the words
        def rep(m):  # '... wheezes: "..." and sits down' -> '... wheezes the line from the voice track, and sits down'
            rest = text[m.end():].lstrip()
            return " the line from the voice track" + ("," if rest[:1].islower() else ".")
        text = re.sub(r':\s*"[^"]+"', rep, text)
        text = text.replace("Only the lines written in quotes are spoken.", "Only the given voice track is spoken.")
    # H3 sometimes burns in its own subtitles on dialogue parts (lion-mouse 768: 2 of 10). cfg 1 = no negative prompt,
    # and a "No subtitles ..." sentence made it WORSE (2 of 3 re-rolls) -> never mention text; re-roll the seed instead.
    with open(stem + "_prompt.txt", "w", encoding="utf-8") as f:
        f.write(text)
    refs = [os.path.join(S.ROOT, "boards", f"{c}.png") for c in p["who"]]
    if p.get("cues"):
        refs.append(render.dialogue_track(S, n, [(t, os.path.join(S.ROOT, "audio", "lines", w))
                                                 for t, w, _ in kt.cues(S, n)]))
        audio = []          # single audio ref -> tela default "forced"
    else:
        audio = ["--audio", "generate"]
    seed = int(seed if seed is not None else p.get("seed", 1000 + n))
    cmd = [TELA, "render", "--checkpoint", CKPT, "--text-encoder", TE, "--lora", "none",
           "--sampler", "er_sde", "--steps", "6", "--cfg", "1.0", "--spark", "on", "--vram-budget", vram,
           *sum([["--ref", r] for r in refs], []), *audio,
           "--size", size, "--frames", str(frames_for(kt.SECONDS)), "--seed", str(seed),
           "--prompt", "@" + stem + "_prompt.txt", "-o", stem + ".mp4"]
    env = dict(os.environ, COMFYUI_MODELS=paths.H3_VAE_ROOT, TELA_MODELS=paths.TELA_MODELS,
               TELA_PREVIEW_PROTO="ansi")
    t0 = time.time()
    res = subprocess.run(["python", CAPPED, str(cap), stem, "--", *cmd], env=env, capture_output=True, text=True)
    result = (res.stdout.strip().splitlines() or ["no RESULT"])[-1]
    log = open(stem + ".log", encoding="utf-8", errors="replace").read() if os.path.exists(stem + ".log") else ""
    perf = re.search(r"total=([\d.]+)s", log)
    ok = os.path.exists(stem + ".mp4") and "exit=0" in result
    print(f"part {n}: {'OK' if ok else 'FAIL'} wall {time.time() - t0:.0f} s, tela total "
          f"{perf.group(1) if perf else '?'} s | {result}", flush=True)
    if ok:
        print("QC ", render.qc_sheet(S, stem + ".mp4", n, tag), flush=True)
    else:
        tail = [l for l in log.splitlines() if l.strip()][-4:]
        print("   " + "\n   ".join(tail), flush=True)
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("parts")
    ap.add_argument("--size", default=paths.C["tela_size"])
    ap.add_argument("--seed", type=int)
    ap.add_argument("--tag", default="t1")
    ap.add_argument("--vram", default=paths.C["tela_vram"])  # 10gb: -3 GB host commit vs 8gb (jack-beanstalk 2026-12-10)
    ap.add_argument("--cap", type=float, default=paths.C["tela_cap_gb"])
    ap.add_argument("--no-quotes", action="store_true", help="leave the spoken words out of the prompt")
    ap.add_argument("--need-gb", type=float, default=paths.C["tela_need_gb"], help="commit free to wait for before each attempt")
    ap.add_argument("--wait-max", type=float, default=600, help="longest wait (s) for ComfyUI to stop / commit")
    ap.add_argument("--attempts", type=int, default=3)
    a = ap.parse_args()
    S = kt.load(a.slug)
    parts = sorted(S.PARTS) if a.parts == "all" else [int(x) for x in a.parts.split(",")]
    failed = []
    for n in parts:
        ok = False
        for attempt in range(a.attempts):
            # jack-beanstalk 2026-12-10: the watchdog kills tela when Windows commit free < 5 GB, and other
            # sessions run ComfyUI on the same GPU; wait for both before EVERY attempt instead of burning retries
            t0 = time.time()
            while time.time() - t0 < a.wait_max:  # both must hold at the same moment
                wait_gpu_free(a.wait_max)
                wait_commit(a.need_gb, a.wait_max)
                if not comfy_running() and commit_free_gb() >= a.need_gb:
                    break
            waited = time.time() - t0
            # 2026-12-11: never start tela when the wait timed out. Attempts made anyway after a 4 h wait took
            # commit free down to 2.6 GB before the watchdog fired (5 live MT5 terminals share that commit).
            if comfy_running() or commit_free_gb() < a.need_gb:
                print(f"part {n}: still not safe after {waited:.0f} s (ComfyUI running or commit free < "
                      f"{a.need_gb} GB); tela not started", flush=True)
                break
            if waited > 1:
                print(f"part {n}: attempt {attempt + 1} after {waited:.0f} s wait (ComfyUI / commit)", flush=True)
            if render_part(S, n, a.size, a.seed, a.tag, a.vram, a.cap, a.no_quotes):
                ok = True
                break
        if not ok:
            failed.append(n)
    print("ALL DONE" + (f", FAILED parts {failed}" if failed else ", no failures"), flush=True)


def commit_free_gb():
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "(Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory"], capture_output=True, text=True)
    try:
        return int(r.stdout.strip()) / 1024 / 1024
    except ValueError:
        return 0.0


def wait_commit(need_gb=26.0, max_s=600):
    """tela needs ~21 GB at 1344x768 (--vram 10gb) plus the 5 GB watchdog margin"""
    t0 = time.time()
    while commit_free_gb() < need_gb and time.time() - t0 < max_s:
        time.sleep(15)
    return time.time() - t0


def comfy_running():
    """True while any python.exe runs ComfyUI\\main.py (another session's job). Filtering on Name keeps the
    PowerShell query from matching its own command line."""
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "@(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | "
                        "Where-Object { $_.CommandLine -like '*ComfyUI*main.py*' }).Count"],
                       capture_output=True, text=True)
    return r.stdout.strip() not in ("", "0")


def wait_gpu_free(max_s=600):
    t0 = time.time()
    while comfy_running() and time.time() - t0 < max_s:
        time.sleep(30)
    return time.time() - t0


if __name__ == "__main__":
    main()
