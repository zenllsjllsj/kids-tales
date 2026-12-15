"""New-story support for the dashboard: OUTLINES.md entries, AI backends, and the prep state of one story
(script approval, voices, board candidates / picks, ambience + music)."""
import glob
import json
import os
import re
import shutil
import urllib.request

import ai_story
import jobs
import kt
import paths
from scan import STORIES, read_json

HOME = os.path.dirname(STORIES)
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,40}$")


def has_story(slug):
    return os.path.isfile(os.path.join(STORIES, slug, "story.py"))


def outlines():
    f = os.path.join(HOME, "OUTLINES.md")
    if not os.path.exists(f):
        return []
    txt = open(f, encoding="utf-8").read()
    out = []
    for m in re.finditer(r"^## (\d+)\. (.+?) · `([a-z0-9-]+)` · ([^\n]*)\n(.*?)(?=^## |\Z)", txt, re.S | re.M):
        num, head, slug, ages, body = m.groups()
        title = re.sub(r"\s*\(.*?\)\s*$", "", head).strip()
        out.append({"num": int(num), "title": title, "head": head, "slug": slug, "ages": ages.strip(),
                    "text": f"## {num}. {head} · {ages.strip()}\n{body.strip().rstrip('-').strip()}",
                    "exists": has_story(slug)})
    return out


def backends():
    ollama_models = []
    try:
        base = paths.C.get("ollama_url") or "http://127.0.0.1:11434"
        with urllib.request.urlopen(base + "/api/tags", timeout=2) as r:
            ollama_models = [m["name"] for m in json.load(r).get("models", [])]
    except Exception:
        pass
    claude = ai_story.find_claude()
    opencode = paths.C.get("opencode_exe") or shutil.which("opencode")
    return {
        "default": paths.C.get("ai_backend") or "claude",
        "list": [
            {"id": "claude", "ok": bool(claude), "where": claude or "", "models": ["opus", "sonnet"],
             "lane": "ai"},
            {"id": "opencode", "ok": bool(opencode), "where": opencode or "",
             "models": [paths.C.get("opencode_model") or ""] + [f"ollama/{m}" for m in ollama_models], "lane": "ai"},
            {"id": "ollama", "ok": bool(ollama_models), "where": paths.C.get("ollama_url") or "http://127.0.0.1:11434",
             "models": ([paths.C.get("ollama_model")] if paths.C.get("ollama_model") else []) +
                       [m for m in ollama_models if m != paths.C.get("ollama_model")], "lane": "gpu"},
            {"id": "openai", "ok": bool(paths.C.get("openai_url")), "where": paths.C.get("openai_url") or "",
             "models": [paths.C.get("openai_model") or ""], "lane": jobs._lane("story", {"backend": "openai"})},
        ],
    }


def ai_meta(slug):
    return read_json(os.path.join(STORIES, slug, "ai.json"), {})


def approve(slug, ok=True):
    p = os.path.join(STORIES, slug, "ai.json")
    m = ai_meta(slug)
    m["approved"] = bool(ok)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
    return m


def rel(p):
    return os.path.relpath(p, HOME).replace("\\", "/")


def state(slug):
    S = kt.load(slug)
    root = S.ROOT
    bdir = os.path.join(root, "boards")
    seeds = list(getattr(S, "BOARD_SEEDS", []))
    chars = []
    for c, desc in getattr(S, "BOARDS", {}).items():
        cands = [{"n": i + 1, "seed": s, "img": rel(os.path.join(bdir, f"{c}_s{s}.png"))}
                 for i, s in enumerate(seeds) if os.path.exists(os.path.join(bdir, f"{c}_s{s}.png"))]
        picked = os.path.join(bdir, f"{c}.png")
        chars.append({"key": c, "desc": desc, "cands": cands,
                      "picked": rel(picked) if os.path.exists(picked) else None})
    lines = [w for *_, w in kt.line_files(S)]
    have_wav = sum(1 for w in lines if os.path.exists(os.path.join(root, "audio", "lines", w)))
    sfx = [{"name": n, "done": os.path.exists(os.path.join(root, "audio", "sfx", f"{n}.flac"))}
           for n in getattr(S, "SFX", {})]
    music = [{"name": n, "done": os.path.exists(os.path.join(root, "audio", "music", f"{n}.flac"))}
             for n in getattr(S, "MUSIC", {})]
    act = {k: [{"id": j["id"], "status": j["status"]} for j in jobs.active(slug, (k,))]
           for k in ("story", "voices", "boards", "music", "pick")}
    meta = ai_meta(slug)
    return {
        "slug": slug, "ai": meta, "approved": meta.get("approved", not meta),   # hand-written stories count as approved
        "voices": {"done": have_wav, "total": len(lines)},
        "boards": {"chars": chars, "seeds": seeds,
                   "choices": rel(os.path.join(bdir, "choices.jpg")) if os.path.exists(os.path.join(bdir, "choices.jpg")) else None,
                   "cast": rel(os.path.join(bdir, "cast.jpg")) if os.path.exists(os.path.join(bdir, "cast.jpg")) else None},
        "sfx": sfx, "music": music, "active": act,
        "storyboard": os.path.exists(os.path.join(root, "storyboard.md")),
    }


def drafting():
    """story jobs still queued/running for folders that have no story.py yet (library placeholders)"""
    out = []
    for j in jobs.listing():
        if j["kind"] == "story" and j["status"] in ("queued", "waiting", "running") and not has_story(j["slug"]):
            out.append({"slug": j["slug"], "title": (j.get("args") or {}).get("title") or j["slug"],
                        "status": j["status"], "id": j["id"], "backend": (j.get("args") or {}).get("backend")})
    return out


def new_story(b):
    slug = (b.get("slug") or "").strip().lower()
    if not SLUG_RE.match(slug):
        raise ValueError("slug: a-z, 0-9 and '-' only")
    if has_story(slug) or jobs.active(slug, ("story",)):
        raise ValueError("this story already exists")
    title = (b.get("title") or "").strip()
    if not title:
        raise ValueError("title is empty")
    outline = ""
    if b.get("outline"):
        o = next((x for x in outlines() if x["slug"] == b["outline"]), None)
        outline = o["text"] if o else ""
    args = {"title": title, "notes": (b.get("notes") or "").strip(), "outline": outline,
            "backend": b.get("backend") or paths.C.get("ai_backend") or "claude", "model": b.get("model") or ""}
    if args["backend"] not in ai_story.BACKENDS:
        raise ValueError("unknown AI backend")
    return jobs.add("story", slug, args=args, label=f"write script · {args['backend']}")
