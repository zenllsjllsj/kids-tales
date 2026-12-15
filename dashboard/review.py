"""Review state per story (stories/<slug>/review.json), prompt overrides (overrides.json) and the take swap.

review.json = {"parts": {"12": {"status": "ok"|"fix"|"", "note": str, "fix_request": str, "fix_at": str,
                               "fix_done": bool, "updated": str}},
               "takes": {"p12_t768b": {"seed": 5012, "at": str}}, "posted": bool, "posted_at": str}
"""
import datetime
import json
import os
import shutil
import threading

from scan import STORIES, MAIN_TAG, read_json

_lock = threading.Lock()


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def _path(slug, name):
    return os.path.join(STORIES, slug, name)


def _write(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def get(slug):
    return read_json(_path(slug, "review.json"), {})


def set_part(slug, n, **fields):
    with _lock:
        r = get(slug)
        p = r.setdefault("parts", {}).setdefault(str(n), {})
        for k, v in fields.items():
            if v is not None:
                p[k] = v
        if fields.get("fix_request"):
            p["fix_at"], p["fix_done"] = now(), False
        if fields.get("status") == "fix" and not p.get("fix_at"):
            p["fix_at"], p["fix_done"] = now(), False
        p["updated"] = now()
        _write(_path(slug, "review.json"), r)
        return p


def set_all(slug, parts, status):
    with _lock:
        r = get(slug)
        for n in parts:
            p = r.setdefault("parts", {}).setdefault(str(n), {})
            if status == "ok" and p.get("status") == "fix":
                continue  # never wipe an open fix request with "approve all"
            p["status"], p["updated"] = status, now()
        _write(_path(slug, "review.json"), r)


def set_posted(slug, posted):
    with _lock:
        r = get(slug)
        r["posted"], r["posted_at"] = bool(posted), now() if posted else None
        _write(_path(slug, "review.json"), r)


def note_take(slug, n, tag, seed):
    with _lock:
        r = get(slug)
        r.setdefault("takes", {})[f"p{n:02d}_{tag}"] = {"seed": seed, "at": now()}
        _write(_path(slug, "review.json"), r)


def all_fixes(slugs):
    out = []
    for s in slugs:
        for n, p in get(s).get("parts", {}).items():
            if p.get("status") == "fix" or p.get("fix_request"):
                out.append({"slug": s, "part": int(n), **p})
    return sorted(out, key=lambda x: (bool(x.get("fix_done")), x.get("fix_at") or ""), reverse=False)


# ---------------------------------------------------------------- prompt overrides

def set_override(slug, n, fields=None, reset=False):
    path = _path(slug, "overrides.json")
    with _lock:
        ov = read_json(path, {})
        if reset:
            ov.pop(str(n), None)
        else:
            cur = ov.setdefault(str(n), {})
            for k, v in (fields or {}).items():
                if k in ("shot", "summary", "retention", "sound") and isinstance(v, str):
                    cur[k] = v
                elif k == "seed" and v not in (None, ""):
                    cur[k] = int(v)
            if not cur:
                ov.pop(str(n), None)
        if ov:
            _write(path, ov)
        elif os.path.exists(path):
            os.remove(path)
        return ov.get(str(n), {})


# ---------------------------------------------------------------- take swap

SIDE = (".mp4", ".log", ".mem.csv", "_prompt.txt")


def pick_take(slug, n, tag, note=""):
    """Make take <tag> the one assemble.py uses (pNN_t768.mp4), the README way: the original goes to pNN_t768a.*
    first, then the chosen take is COPIED to pNN_t768.* (the take itself stays). Logged in tela/reroll_list.txt."""
    tdir, qdir = os.path.join(STORIES, slug, "tela"), os.path.join(STORIES, slug, "qc")
    stem = lambda t: os.path.join(tdir, f"p{n:02d}_{t}")  # noqa: E731
    if tag == MAIN_TAG:
        return "already chosen"
    src = stem(tag) + ".mp4"
    if not os.path.exists(src):
        raise ValueError(f"no take {tag} for part {n}")
    with _lock:
        main = stem(MAIN_TAG) + ".mp4"
        if os.path.exists(main):
            size = os.path.getsize(main)
            others = [f for f in os.listdir(tdir) if f.startswith(f"p{n:02d}_{MAIN_TAG}") and f.endswith(".mp4")
                      and f != f"p{n:02d}_{MAIN_TAG}.mp4"]
            is_copy = any(os.path.getsize(os.path.join(tdir, f)) == size for f in others)
            if not is_copy:
                # the current main is a unique original: keep it as 'a' (or the next free letter)
                keep = MAIN_TAG + "a"
                if os.path.exists(stem(keep) + ".mp4"):
                    keep = next(MAIN_TAG + c for c in "bcdefghijklmnopqrstuvwxyz"
                                if not os.path.exists(stem(MAIN_TAG + c) + ".mp4"))
                for ext in SIDE:
                    if os.path.exists(stem(MAIN_TAG) + ext):
                        os.replace(stem(MAIN_TAG) + ext, stem(keep) + ext)
                q = os.path.join(qdir, f"p{n:02d}_s{MAIN_TAG}.jpg")
                if os.path.exists(q):
                    os.replace(q, os.path.join(qdir, f"p{n:02d}_s{keep}.jpg"))
        for ext in SIDE:
            if os.path.exists(stem(tag) + ext):
                shutil.copyfile(stem(tag) + ext, stem(MAIN_TAG) + ext)
            elif ext != ".mp4" and os.path.exists(stem(MAIN_TAG) + ext):
                os.remove(stem(MAIN_TAG) + ext)
        q = os.path.join(qdir, f"p{n:02d}_s{tag}.jpg")
        if os.path.exists(q):
            shutil.copyfile(q, os.path.join(qdir, f"p{n:02d}_s{MAIN_TAG}.jpg"))
        with open(os.path.join(tdir, "reroll_list.txt"), "a", encoding="utf-8") as f:
            f.write(f"p{n:02d}: dashboard {now()} picked take {tag}" + (f" ({note})" if note else "") + "\n")
    return "ok"
