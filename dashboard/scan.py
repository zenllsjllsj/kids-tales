"""Read the kids-tales story folders for the dashboard (read only).

Every story is stories/<slug>/story.py (loaded with engine/kt.load, so overrides.json applies) plus the files the
engine writes: tela/pNN_<tag>.mp4 takes (+ .log, .mem.csv, _prompt.txt), qc/pNN_s<tag>.jpg sheets, audio/, boards/,
out/. Results are cached by the mtime of story.py / overrides.json; file lists are read fresh on every call.
"""
import json
import os
import re
import subprocess
import sys
import threading

DASH = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(DASH)
ENGINE = os.path.join(HOME, "engine")
STORIES = os.path.join(HOME, "stories")
if ENGINE not in sys.path:
    sys.path.insert(0, ENGINE)
import kt  # noqa: E402

MAIN_TAG = "t768"
SECONDS = kt.SECONDS
# episode numbers: post_meta.ORDER starts at ep. 2 (ep. 1 = The Frog Prince, separate folder), then the script queue
ORDER = ["tortoise-hare", "lion-mouse", "three-pigs", "little-red-hen", "elves-shoemaker", "ugly-duckling",
         "goldilocks", "stone-soup", "emperors-new-clothes", "jack-beanstalk", "golden-goose", "boy-cried-wolf",
         "ant-grasshopper", "town-country-mouse", "billy-goats-gruff", "gingerbread-man", "enormous-turnip",
         "bremen-musicians", "princess-pea", "king-midas", "porridge-pot"]

_lock = threading.Lock()
_story_cache = {}   # slug -> (key, data)
_dur_cache = {}     # path -> (mtime, seconds)


def slugs():
    out = [d for d in os.listdir(STORIES) if os.path.isfile(os.path.join(STORIES, d, "story.py"))]
    rank = {s: i for i, s in enumerate(ORDER)}
    return sorted(out, key=lambda s: (rank.get(s, 999), s))


def episode(slug):
    return ORDER.index(slug) + 2 if slug in ORDER else None


def _mtime(p):
    try:
        return os.path.getmtime(p)
    except OSError:
        return 0


def ass_to_hex(c):
    """ASS colour &H00BBGGRR -> #RRGGBB"""
    m = re.match(r"&H[0-9A-Fa-f]{2}([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})", c or "")
    return f"#{m.group(3)}{m.group(2)}{m.group(1)}".lower() if m else "#888888"


def acts_of(src, part_numbers):
    """{part: (act_no, act_name)} from '# --- act N: name ---' comments, PARTS block first, then LINES"""
    lines = src.splitlines()

    def scan(start_pat, item_pat):
        start = next((i for i, l in enumerate(lines) if re.match(start_pat, l)), None)
        if start is None:
            return {}
        out, cur = {}, None
        for l in lines[start + 1:]:
            if re.match(r"^\S", l):          # block ended (next top-level statement)
                break
            m = re.match(r"^\s*#\s*-*\s*act\s*(\d+)\s*:\s*(.*?)\s*-*\s*$", l, re.I)
            if m:
                cur = (int(m.group(1)), m.group(2).strip())
                continue
            m = re.match(item_pat, l)
            if m and cur:
                out.setdefault(int(m.group(1)), cur)
        return out

    found = scan(r"^PARTS\s*=", r"^\s{2,}(\d+)\s*:")
    if len(found) < len(part_numbers) // 2:
        found = scan(r"^LINES\s*=", r"^\s*\((\d+)\s*,") or found
    if not found:
        return {n: ((n - 1) // 10 + 1, f"{(n - 1) // 10 * 10 + 1}-{(n - 1) // 10 * 10 + 10}") for n in part_numbers}
    last = (1, "")
    out = {}
    for n in sorted(part_numbers):         # parts without a comment inherit the act before them
        last = found.get(n, last)
        out[n] = last
    return out


def load_story(slug):
    root = os.path.join(STORIES, slug)
    key = (_mtime(os.path.join(root, "story.py")), _mtime(os.path.join(root, "overrides.json")))
    with _lock:
        hit = _story_cache.get(slug)
        if hit and hit[0] == key:
            return hit[1]
    S = kt.load(slug)
    src = open(os.path.join(root, "story.py"), encoding="utf-8").read()
    parts = getattr(S, "PARTS", {})
    acts = acts_of(src, list(parts))
    colors = {k: ass_to_hex(v) for k, v in getattr(S, "COLOR", {}).items()}
    lines = {}
    for p, who, text in getattr(S, "LINES", []):
        lines.setdefault(p, []).append({"who": who, "text": text, "color": colors.get(who, "#e8c547")})
    ov = read_json(os.path.join(root, "overrides.json"), {})
    pdata = {}
    for n, p in parts.items():
        pdata[n] = {
            "n": n, "who": list(p.get("who", [])), "summary": p.get("summary", ""), "shot": p.get("shot", ""),
            "sound": p.get("sound", ""), "retention": p.get("retention", ""), "seed": int(p.get("seed", 1000 + n)),
            "dialogue": bool(p.get("cues")), "act": acts[n][0], "act_name": acts[n][1],
            "lines": lines.get(n, []), "override": ov.get(str(n), {}),
        }
    data = {
        "slug": slug, "title": getattr(S, "TITLE", slug), "subtitle": getattr(S, "SUBTITLE", ""),
        "moral": getattr(S, "MORAL", ""), "note": getattr(S, "NOTE", ""), "risk": list(getattr(S, "RISK", [])),
        "out_name": getattr(S, "OUT_NAME", slug.replace("-", "_")), "n_lines": len(getattr(S, "LINES", [])),
        "cast": {c: (getattr(S, "DESC", {}) or {}).get(c, "") for c in getattr(S, "BOARDS", {})},
        "colors": colors, "parts": pdata,
    }
    with _lock:
        _story_cache[slug] = (key, data)
    return data


def read_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def _ls(d):
    try:
        return os.listdir(d)
    except OSError:
        return []


TAKE_RE = re.compile(r"^p(\d{2,3})_([A-Za-z0-9]+(?:_\d{5})?)\.mp4$")


def takes_of(slug):
    """{part: {tag: {size, mtime, prompt, log, qc}}} for every tela/pNN_<tag>.mp4"""
    root = os.path.join(STORIES, slug)
    tdir, qdir = os.path.join(root, "tela"), os.path.join(root, "qc")
    names = set(_ls(tdir))
    qcs = set(_ls(qdir))
    out = {}
    for f in names:
        m = TAKE_RE.match(f)
        if not m:
            continue
        n, tag = int(m.group(1)), m.group(2)
        st = os.stat(os.path.join(tdir, f))
        stem = f[:-4]
        out.setdefault(n, {})[tag] = {
            "tag": tag, "size": st.st_size, "mtime": st.st_mtime,
            "file": f"stories/{slug}/tela/{f}",
            "prompt": f"stories/{slug}/tela/{stem}_prompt.txt" if stem + "_prompt.txt" in names else None,
            "log": stem + ".log" in names, "mem": stem + ".mem.csv" in names,
            "qc": f"stories/{slug}/qc/p{n:02d}_s{tag}.jpg" if f"p{n:02d}_s{tag}.jpg" in qcs else None,
        }
    # which re-roll the chosen t768 is a copy of (same byte size)
    for n, tk in out.items():
        main = tk.get(MAIN_TAG)
        if main:
            same = [t for t, v in tk.items() if t != MAIN_TAG and v["size"] == main["size"]]
            main["same_as"] = sorted(same)[-1] if same else None
            if main["same_as"] and tk[main["same_as"]]["qc"]:
                main["qc"] = tk[main["same_as"]]["qc"]   # p25_st768.jpg may still be the old take's sheet
    return out


def take_stats(slug, n, tag):
    """render time + memory peak from pNN_<tag>.log / .mem.csv"""
    stem = os.path.join(STORIES, slug, "tela", f"p{n:02d}_{tag}")
    res = {}
    try:
        log = open(stem + ".log", encoding="utf-8", errors="replace").read()
        m = re.search(r"total=([\d.]+)s", log)
        if m:
            res["tela_s"] = float(m.group(1))
        m = re.search(r"(\d+(?:\.\d+)?) s at ([\d.]+) MP", log)
        if m:
            res["mp"] = float(m.group(2))
        m = re.search(r"peak_mib=(\d+)", log)
        if m:
            res["vram_peak_gb"] = round(int(m.group(1)) / 1024, 1)
    except OSError:
        pass
    try:
        rows = open(stem + ".mem.csv", encoding="utf-8").read().splitlines()[1:]
        vals = [r.split(",") for r in rows if r.count(",") >= 3]
        if vals:
            res["job_peak_gb"] = max(float(v[3]) for v in vals)
            res["min_commit_free_gb"] = min(float(v[2]) for v in vals)
            res["wall_s"] = len(vals)
    except (OSError, ValueError):
        pass
    return res


def duration(path):
    mt = _mtime(path)
    if not mt:
        return None
    hit = _dur_cache.get(path)
    if hit and hit[0] == mt:
        return hit[1]
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                           capture_output=True, text=True, timeout=20, creationflags=0x08000000)
        d = float(r.stdout.strip())
    except (ValueError, OSError, subprocess.SubprocessError):
        d = None
    _dur_cache[path] = (mt, d)
    return d


def outputs(slug, out_name):
    od = os.path.join(STORIES, slug, "out")
    files = _ls(od)
    final = next((f for f in (f"{out_name}_tela.mp4", f"{out_name}.mp4") if f in files), None)
    share = next((f for f in (f"{out_name}_share.mp4", f"{out_name}_tela_share.mp4") if f in files), None)
    res = {"final": f"stories/{slug}/out/{final}" if final else None,
           "share": f"stories/{slug}/out/{share}" if share else None,
           "youtube": "youtube.txt" in files,
           "final_s": duration(os.path.join(od, final)) if final else None}
    if final:
        res["final_mtime"] = _mtime(os.path.join(od, final))
    return res


def stages(slug, d, takes, review, outs):
    root = os.path.join(STORIES, slug)
    n_parts = len(d["parts"])
    lines_dir = _ls(os.path.join(root, "audio", "lines"))
    rendered = sum(1 for n in d["parts"] if MAIN_TAG in takes.get(n, {}))
    approved = sum(1 for n in d["parts"] if (review.get("parts", {}).get(str(n), {}).get("status") == "ok"))
    return {
        "script": True,
        "voices": len([f for f in lines_dir if f.endswith(".wav")]) >= d["n_lines"] > 0,
        "cast": os.path.exists(os.path.join(root, "boards", "cast.jpg")),
        "music": bool([f for f in _ls(os.path.join(root, "audio", "music")) if f.endswith((".flac", ".wav"))]),
        "rendered": rendered, "parts": n_parts, "approved": approved,
        "assembled": bool(outs["final"]), "post_text": outs["youtube"],
        "posted": bool(review.get("posted")),
    }


def summary(slug, review):
    try:
        d = load_story(slug)
    except BaseException as e:  # a broken story.py must not take the library down
        return {"slug": slug, "title": slug, "error": f"{type(e).__name__}: {e}"}
    tk = takes_of(slug)
    outs = outputs(slug, d["out_name"])
    st = stages(slug, d, tk, review, outs)
    fixes = sum(1 for v in review.get("parts", {}).values() if v.get("status") == "fix")
    cast = os.path.join(STORIES, slug, "boards", "cast.jpg")
    return {"slug": slug, "title": d["title"], "subtitle": d["subtitle"], "episode": episode(slug),
            "parts": len(d["parts"]), "length_s": len(d["parts"]) * SECONDS, "final_s": outs["final_s"],
            "cast_img": f"stories/{slug}/boards/cast.jpg" if os.path.exists(cast) else None,
            "stages": st, "fixes": fixes, "final": outs["final"], "share": outs["share"]}


def detail(slug, review):
    d = load_story(slug)
    tk = takes_of(slug)
    outs = outputs(slug, d["out_name"])
    root = os.path.join(STORIES, slug)
    rp = review.get("parts", {})
    parts = []
    for n in sorted(d["parts"]):
        p = dict(d["parts"][n])
        takes = tk.get(n, {})
        p["takes"] = sorted(takes.values(), key=lambda t: (t["tag"] != MAIN_TAG, t["tag"]))
        p["review"] = rp.get(str(n), {})
        p["has_main"] = MAIN_TAG in takes
        parts.append(p)
    boards = sorted(f for f in _ls(os.path.join(root, "boards")) if f.endswith((".png", ".jpg")))
    grids = sorted(f for f in _ls(os.path.join(root, "qc")) if f.startswith(("grid_", "final_grid")))
    return {
        **{k: d[k] for k in ("slug", "title", "subtitle", "moral", "note", "risk", "out_name", "cast", "colors")},
        "episode": episode(slug), "parts": parts, "outputs": outs,
        "stages": stages(slug, d, tk, review, outs),
        "boards": [f"stories/{slug}/boards/{f}" for f in boards],
        "grids": [f"stories/{slug}/qc/{f}" for f in grids],
        "has_storyboard": os.path.exists(os.path.join(root, "storyboard.md")),
        "reroll_list": _read(os.path.join(root, "tela", "reroll_list.txt")),
        "posted": bool(review.get("posted")), "posted_at": review.get("posted_at"),
    }


def _read(p, limit=200_000):
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read(limit)
    except OSError:
        return None


def next_tag(slug, n):
    """t768 when the part has no take yet, else the next free letter from b (a is kept for the original)"""
    names = set(_ls(os.path.join(STORIES, slug, "tela")))
    if f"p{n:02d}_{MAIN_TAG}.mp4" not in names:
        return MAIN_TAG, 0
    for i, ch in enumerate("bcdefghijklmnopqrstuvwxyz", start=1):
        if not any(x.startswith(f"p{n:02d}_{MAIN_TAG}{ch}") for x in names):
            return MAIN_TAG + ch, i
    raise RuntimeError("no free take letter")
