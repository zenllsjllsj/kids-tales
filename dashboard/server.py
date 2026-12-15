"""Tela Kids dashboard: local web UI for the kids-tales videos (127.0.0.1 only, Python standard library only).

  python server.py [--port 3600] [--dry-run]

Pages in web/, JSON under /api/, media under /media?p=<path relative to kids-tales> (HTTP Range for video seeking),
thumbnails under /thumb and /img. Files are served only from kids-tales/stories and dashboard/web.
"""
import argparse
import json
import mimetypes
import os
import re
import subprocess
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import jobs
import review
import scan
import sysinfo
import prep  # noqa: E402  (after scan: needs engine on sys.path)

HOME = scan.HOME
WEB = os.path.join(scan.DASH, "web")
CACHE = os.path.join(scan.DASH, "cache")
NO_WINDOW = 0x08000000
_thumb_sem = threading.Semaphore(2)
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/plain", ".txt")
mimetypes.add_type("text/plain", ".md")


def safe_path(rel):
    """kids-tales relative path -> absolute path, only inside stories/"""
    p = os.path.realpath(os.path.join(HOME, rel.replace("/", os.sep)))
    root = os.path.realpath(scan.STORIES) + os.sep
    if not p.startswith(root):
        raise PermissionError(rel)
    return p


def thumb_video(slug, n, tag, width=320):
    src = os.path.join(scan.STORIES, slug, "tela", f"p{n:02d}_{tag}.mp4")
    if not os.path.exists(src):
        return None
    mt = int(os.path.getmtime(src))
    d = os.path.join(CACHE, slug)
    dst = os.path.join(d, f"p{n:02d}_{tag}_{mt}_{width}.jpg")
    if not os.path.exists(dst):
        os.makedirs(d, exist_ok=True)
        with _thumb_sem:
            if not os.path.exists(dst):
                subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "3", "-i", src,
                                "-frames:v", "1", "-vf", f"scale={width}:-2", "-q:v", "4", dst + ".tmp.jpg"],
                               capture_output=True, timeout=60, creationflags=NO_WINDOW)
                if os.path.exists(dst + ".tmp.jpg"):
                    os.replace(dst + ".tmp.jpg", dst)
    return dst if os.path.exists(dst) else None


def thumb_image(rel, width):
    from PIL import Image
    src = safe_path(rel)
    mt = int(os.path.getmtime(src))
    key = re.sub(r"[^A-Za-z0-9_.-]", "_", rel)
    dst = os.path.join(CACHE, "img", f"{key}_{mt}_{width}.jpg")
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with _thumb_sem:
            im = Image.open(src).convert("RGB")
            im.thumbnail((width, width * 4))
            im.save(dst + ".tmp.jpg", "JPEG", quality=85)
            os.replace(dst + ".tmp.jpg", dst)
    return dst


def story_payload(slug):
    d = scan.detail(slug, review.get(slug))
    states = jobs.part_states(slug)
    for p in d["parts"]:
        p["job"] = states.get(p["n"])
    d["next"] = _neighbour(slug, +1)
    d["prev"] = _neighbour(slug, -1)
    return d


def _neighbour(slug, step):
    s = scan.slugs()
    i = s.index(slug) + step if slug in s else -1
    return s[i] if 0 <= i < len(s) else None


class H(BaseHTTPRequestHandler):
    server_version = "TelaKids/1.0"

    def log_message(self, fmt, *args):  # quiet
        pass

    # ------------------------------------------------------------ helpers
    def send_json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def send_file(self, path, ctype=None, cache=False):
        size = os.path.getsize(path)
        ctype = ctype or mimetypes.guess_type(path)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/javascript", "text/javascript"):
            ctype += "; charset=utf-8"
        rng = self.headers.get("Range")
        start, end = 0, size - 1
        m = re.match(r"bytes=(\d*)-(\d*)", rng or "")
        if m and (m.group(1) or m.group(2)):
            if m.group(1):
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else size - 1
            else:
                start = max(size - int(m.group(2)), 0)
            end = min(end, size - 1)
            if start > end:
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{size}")
                self.end_headers()
                return
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        else:
            self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Cache-Control", "max-age=3600" if cache else "no-cache")
        self.end_headers()
        if self.command == "HEAD":
            return
        with open(path, "rb") as f:
            f.seek(start)
            left = end - start + 1
            try:
                while left > 0:
                    chunk = f.read(min(1 << 20, left))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    left -= len(chunk)
            except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
                pass

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}") if n else {}

    # ------------------------------------------------------------ routes
    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        path = u.path
        try:
            if path == "/api/system":
                s = sysinfo.public()
                s["queue"] = sum(1 for j in jobs.listing() if j["status"] in ("queued", "waiting", "running"))
                s["need_gb"] = jobs.settings()["need_gb"]
                s["dry_run"] = jobs.DRY_RUN
                return self.send_json(s)
            if path == "/api/stories":
                return self.send_json([scan.summary(s, review.get(s)) for s in scan.slugs()])
            m = re.match(r"^/api/story/([a-z0-9_-]+)$", path)
            if m:
                return self.send_json(story_payload(m.group(1)))
            m = re.match(r"^/api/story/([a-z0-9_-]+)/stats/(\d+)/([A-Za-z0-9_]+)$", path)
            if m:
                return self.send_json(scan.take_stats(m.group(1), int(m.group(2)), m.group(3)))
            m = re.match(r"^/api/story/([a-z0-9_-]+)/text/(storyboard|youtube)$", path)
            if m:
                f = "storyboard.md" if m.group(2) == "storyboard" else os.path.join("out", "youtube.txt")
                p = os.path.join(scan.STORIES, m.group(1), f)
                return self.send_json({"text": open(p, encoding="utf-8").read() if os.path.exists(p) else None})
            if path == "/api/outlines":
                return self.send_json(prep.outlines())
            if path == "/api/ai":
                return self.send_json(prep.backends())
            if path == "/api/drafting":
                return self.send_json(prep.drafting())
            m = re.match(r"^/api/story/([a-z0-9_-]+)/prep$", path)
            if m:
                return self.send_json(prep.state(m.group(1)))
            if path == "/api/fixes":
                return self.send_json(review.all_fixes(scan.slugs()))
            if path == "/api/jobs":
                s = sysinfo.public()
                own = {j.get("pid") for j in jobs.listing() if j["status"] == "running"}
                ext = sysinfo.outside_renders(own)
                ext_pids = {e["pid"] for e in ext}
                return self.send_json({"jobs": jobs.listing(), "tela": s.get("tela", []), "comfy": s.get("comfy", []),
                                       "external": ext,
                                       "scripts": [x for x in s.get("scripts", []) if x["pid"] not in own
                                                   and x["ppid"] not in own and x["pid"] not in ext_pids]})
            m = re.match(r"^/api/jobs/(\d+)/log$", path)
            if m:
                return self.send_json({"text": jobs.tail(m.group(1), int(q.get("lines", 40)))})
            if path == "/api/settings":
                return self.send_json(jobs.settings())
            if path == "/media":
                return self.send_file(safe_path(q["p"]))
            m = re.match(r"^/thumb/([a-z0-9_-]+)/(\d+)/([A-Za-z0-9_]+)$", path)
            if m:
                t = thumb_video(m.group(1), int(m.group(2)), m.group(3), int(q.get("w", 320)))
                if not t:
                    return self.send_json({"error": "no clip"}, 404)
                return self.send_file(t, "image/jpeg", cache=True)
            if path == "/img":
                return self.send_file(thumb_image(q["p"], int(q.get("w", 400))), "image/jpeg", cache=True)
            # static
            rel = "index.html" if path in ("/", "") else path.lstrip("/")
            p = os.path.realpath(os.path.join(WEB, rel))
            if p.startswith(os.path.realpath(WEB)) and os.path.isfile(p):
                return self.send_file(p)
            return self.send_json({"error": "not found"}, 404)
        except PermissionError:
            return self.send_json({"error": "forbidden"}, 403)
        except FileNotFoundError:
            return self.send_json({"error": "not found"}, 404)
        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            return None
        except Exception as e:
            traceback.print_exc()
            return self.send_json({"error": f"{type(e).__name__}: {e}"}, 500)

    def do_POST(self):
        u = urlparse(self.path)
        path = u.path
        try:
            if self.headers.get("Origin") not in (None, f"http://127.0.0.1:{self.server.server_port}",
                                                  f"http://localhost:{self.server.server_port}"):
                return self.send_json({"error": "bad origin"}, 403)
            b = self.body()
            if path == "/api/story_new":
                return self.send_json({"job": prep.new_story(b)})
            slug = b.get("slug")
            if slug is not None and slug not in scan.slugs():
                return self.send_json({"error": "unknown story"}, 400)
            if path == "/api/review":
                n = int(b["part"])
                return self.send_json(review.set_part(slug, n, status=b.get("status"), note=b.get("note"),
                                                      fix_request=b.get("fix_request")))
            if path == "/api/review/all":
                parts = sorted(scan.load_story(slug)["parts"])
                review.set_all(slug, parts, b["status"])
                return self.send_json({"ok": True})
            if path == "/api/fix/done":
                return self.send_json(review.set_part(slug, int(b["part"]), fix_done=bool(b.get("done", True))))
            if path == "/api/posted":
                review.set_posted(slug, b.get("posted"))
                return self.send_json({"ok": True})
            if path == "/api/pick":
                n = int(b["part"])
                if n in jobs.busy_parts(slug):
                    return self.send_json({"error": "part is queued or rendering"}, 409)
                return self.send_json({"result": review.pick_take(slug, n, b["tag"], b.get("note", ""))})
            if path == "/api/override":
                n = int(b["part"])
                if n in jobs.busy_parts(slug):
                    return self.send_json({"error": "part is queued or rendering"}, 409)
                return self.send_json({"override": review.set_override(slug, n, b.get("fields"), b.get("reset"))})
            if path == "/api/jobs":
                return self.send_json(self.new_jobs(b))
            if path == "/api/approve_script":
                return self.send_json(prep.approve(slug, b.get("approved", True)))
            m = re.match(r"^/api/jobs/(\d+)/cancel$", path)
            if m:
                return self.send_json({"result": jobs.cancel(m.group(1))})
            if path == "/api/jobs/reorder":
                jobs.reorder(b["ids"])
                return self.send_json({"ok": True})
            if path == "/api/jobs/clear":
                jobs.clear_history()
                return self.send_json({"ok": True})
            if path == "/api/settings":
                return self.send_json(jobs.save_settings(b))
            return self.send_json({"error": "not found"}, 404)
        except ValueError as e:
            return self.send_json({"error": str(e)}, 400)
        except Exception as e:
            traceback.print_exc()
            return self.send_json({"error": f"{type(e).__name__}: {e}"}, 500)

    def new_jobs(self, b):
        """reroll: one job per part (own seed + next take letter); missing: one t768 job for every part without a
        take; render: the given parts as t768 if they have none; qc / assemble: one cpu job"""
        slug, kind = b["slug"], b["kind"]
        st = scan.load_story(slug)
        busy = jobs.busy_parts(slug)
        made = []
        if kind == "reroll":
            for n in [int(x) for x in b["parts"]]:
                if n in busy:
                    continue
                tag, k = scan.next_tag(slug, n)
                base = int(st["parts"][n]["seed"])
                seed = int(b["seed"]) if b.get("seed") not in (None, "") and len(b["parts"]) == 1 else \
                    (base + 1000 * k if k else None)
                made.append(jobs.add("render", slug, [n], tag=tag, seed=seed, label=f"re-roll p{n:02d} → {tag}"))
        elif kind in ("missing", "render"):
            tk = scan.takes_of(slug)
            want = sorted(st["parts"]) if kind == "missing" else [int(x) for x in b["parts"]]
            parts = [n for n in want if scan.MAIN_TAG not in tk.get(n, {}) and n not in busy]
            if parts:
                made.append(jobs.add("render", slug, parts, tag=scan.MAIN_TAG,
                                     label=f"render {len(parts)} missing part(s)"))
        elif kind == "qc":
            parts = [int(x) for x in b.get("parts") or sorted(st["parts"])]
            made.append(jobs.add("qc", slug, parts, tag=b.get("tag") or scan.MAIN_TAG,
                                 label=f"QC grid p{min(parts)}-{max(parts)}"))
        elif kind == "assemble":
            made.append(jobs.add("assemble", slug, label="assemble + share + post text"))
        elif kind == "revise":
            if jobs.active(slug, ("story",)):
                raise ValueError("a script job is already queued for this story")
            notes = (b.get("notes") or "").strip()
            if not notes:
                raise ValueError("write what to change")
            m = prep.ai_meta(slug)
            args = {"title": st["title"], "notes": "", "outline": "", "revise": notes,
                    "backend": b.get("backend") or m.get("backend") or "", "model": b.get("model") or ""}
            made.append(jobs.add("story", slug, args=args, label=f"revise script · {args['backend'] or 'default'}"))
        elif kind in ("voices", "boards", "music"):
            if jobs.active(slug, (kind,)):
                raise ValueError("already queued")
            made.append(jobs.add(kind, slug, label={"voices": "voices (edge-tts)", "boards": "character boards (ComfyUI)",
                                                    "music": "ambience + music (ComfyUI)"}[kind]))
        elif kind == "pick":
            picks = {str(k): int(v) for k, v in (b.get("picks") or {}).items()}
            if not picks:
                raise ValueError("no picks")
            made.append(jobs.add("pick", slug, args={"picks": picks}, label="pick boards → cast.jpg"))
        else:
            raise ValueError("unknown kind")
        return {"jobs": made}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=3600)
    ap.add_argument("--dry-run", action="store_true", help="render jobs run fake_render.py (no GPU)")
    a = ap.parse_args()
    jobs.DRY_RUN = a.dry_run
    jobs.start_workers()
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), H)
    srv.daemon_threads = True
    print(f"Tela Kids dashboard on http://127.0.0.1:{a.port}" + ("  (DRY RUN)" if a.dry_run else ""), flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
