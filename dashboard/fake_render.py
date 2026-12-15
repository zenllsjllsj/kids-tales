"""Dry-run stand-in for tela_render.py (server --dry-run): no GPU, no files, same log lines.

  python fake_render.py 3,4,5 [seconds_per_part]
"""
import sys
import time

parts = [int(x) for x in sys.argv[1].split(",")]
per = float(sys.argv[2]) if len(sys.argv) > 2 else 6
for n in parts:
    print(f"part {n}: attempt 1 after 2 s wait (ComfyUI / commit)", flush=True)
    time.sleep(per)
    print(f"part {n}: OK wall {per:.0f} s, tela total {per - 1:.2f} s | RESULT exit=0 wall_s={per} job_peak_gb=0 "
          f"cap_gb=25.0 killed_low_commit=False  (DRY RUN, nothing rendered)", flush=True)
print("ALL DONE, no failures", flush=True)
