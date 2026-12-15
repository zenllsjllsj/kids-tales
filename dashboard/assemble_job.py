"""Dashboard 'assemble' job: the tela edit, a smaller share copy (CRF 21) and the post text, one after another.

  python assemble_job.py <slug>      (run from kids-tales/engine)
"""
import os
import subprocess
import sys

ENGINE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine")
sys.path.insert(0, ENGINE)
import kt  # noqa: E402

slug = sys.argv[1]
S = kt.load(slug)
env = dict(os.environ, SOURCE="tela", TELA_TAG="t768")
print(f"== assemble {slug}", flush=True)
r = subprocess.run([sys.executable, "-u", "assemble.py", slug], cwd=ENGINE, env=env)
if r.returncode:
    sys.exit(f"assemble.py failed ({r.returncode})")
out = os.path.join(S.ROOT, "out")
final = os.path.join(out, f"{S.OUT_NAME}_tela.mp4")
share = os.path.join(out, f"{S.OUT_NAME}_share.mp4")
print(f"== share copy -> {share}", flush=True)
r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", final, "-c:v", "libx264", "-crf", "21",
                    "-preset", "medium", "-c:a", "copy", "-movflags", "+faststart", share])
if r.returncode:
    sys.exit(f"ffmpeg share copy failed ({r.returncode})")
print(f"   {os.path.getsize(share) / 1e6:.0f} MB", flush=True)
print("== post text", flush=True)
r = subprocess.run([sys.executable, "-u", "post_meta.py", "--all"], cwd=ENGINE)
print("ASSEMBLE_EXIT", r.returncode, flush=True)
sys.exit(r.returncode)
