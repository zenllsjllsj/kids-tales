"""ComfyUI step for the dashboard's GPU lane: boards (Qwen-Image 2.1 Turbo) or music/ambience (Stable Audio + ACE-Step).

  python comfy_job.py boards <slug>    -> boards/<char>_s<seed>.png, contact.jpg, choices.jpg
  python comfy_job.py music <slug>     -> audio/sfx/*.flac, audio/music/*.flac (skips existing)

The GPU lane only starts this when the GPU has been quiet (no tela, no ComfyUI, no GPU script). Then:
wait for commit free >= tela_need_gb, start a fresh lean ComfyUI, run the step, and ALWAYS close ComfyUI again
(only python.exe running ComfyUI\\main.py, by PID) so the next tela job is not blocked.
"""
import os
import subprocess
import sys
import time

DASH = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(DASH), "engine")
sys.path.insert(0, ENGINE)
os.chdir(ENGINE)
import kt  # noqa: E402
import paths  # noqa: E402

NO_WINDOW = 0x08000000
try:
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass


def log(m):
    print(f"{time.strftime('%H:%M:%S')} {m}", flush=True)


def commit_free_gb():
    r = subprocess.run(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory"],
                       capture_output=True, text=True, creationflags=NO_WINDOW)
    return int(r.stdout.strip() or 0) / 1024 / 1024


def comfy_pids():
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine "
                        "-like '*ComfyUI\\main.py*' } | ForEach-Object { $_.ProcessId }"],
                       capture_output=True, text=True, creationflags=NO_WINDOW)
    return [int(x) for x in r.stdout.split() if x.isdigit()]


def stop_comfy():
    try:
        kt.free()
    except Exception:
        pass
    for pid in comfy_pids():
        subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True, creationflags=NO_WINDOW)
        log(f"ComfyUI pid {pid} stopped")


def main(step, slug):
    need = float(paths.C["tela_need_gb"])
    t0 = time.time()
    while (free := commit_free_gb()) < need:
        if time.time() - t0 > 6 * 3600:
            sys.exit(f"commit free stayed below {need} GB for 6 h")
        log(f"waiting for commit free {free:.1f} / {need} GB")
        time.sleep(60)
    if comfy_pids():
        sys.exit("ComfyUI is already running (someone else's job?): not touching it")
    log(f"starting ComfyUI (commit free {free:.1f} GB)")
    code = 1
    try:
        kt.restart_comfy()
        env = {**os.environ, "PYTHONIOENCODING": "utf-8", "RESTART": "0"}
        steps = [["boards.py", slug], ["boards.py", slug, "sheet"]] if step == "boards" else [["audio_gen.py", slug]]
        for s in steps:
            log("run " + " ".join(s))
            code = subprocess.call([sys.executable, "-u", *s], cwd=ENGINE, env=env)
            if code:
                break
    finally:
        stop_comfy()
    log("DONE" if code == 0 else f"failed (exit {code})")
    sys.exit(code)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("boards", "music"):
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
