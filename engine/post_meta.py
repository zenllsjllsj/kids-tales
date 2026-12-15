"""Post text (title, description, tags, settings) for a finished story, in the same layout as frog-prince's
out/youtube.txt. Reads POST from stories/<slug>/story.py:

  POST = {"title": ..., "hook": ..., "lesson": ..., "ages": "3–8", "based_on": ..., "th": Thai paragraph,
          "chapters": {first_part: "chapter name", ...} (optional, long stories), "hashtags": [...], "tags": [...],
          "thumb": thumbnail idea, "video": file name in out/}

  python post_meta.py <slug> [<slug> ...]   -> stories/<slug>/out/youtube.txt (+ checks YouTube's limits)
  python post_meta.py --all                 -> every story with POST + frog-prince, combined into kids-tales/POSTS.md
"""
import os
import sys

import kt

TITLE_SEC, END_SEC = 3.5, 4.5  # same as assemble.py
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FROG = __import__("paths").C["frog_youtube"]   # episode 1 lives outside this repo; "" = not on this PC
ORDER = ["tortoise-hare", "lion-mouse", "three-pigs", "little-red-hen", "elves-shoemaker", "ugly-duckling",
         "goldilocks", "stone-soup", "emperors-new-clothes", "jack-beanstalk", "golden-goose", "boy-cried-wolf", "ant-grasshopper"]


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def tag_chars(tags):
    """YouTube's 500-character tag limit counts commas, and a tag with a space counts its two quotes too"""
    return sum(len(t) + (2 if " " in t else 0) for t in tags) + len(tags) - 1


def build(slug):
    S = kt.load(slug)
    P = S.POST
    total = TITLE_SEC + len(S.PARTS) * kt.SECONDS + END_SEC
    desc = [P["hook"], "", f"⭐ Lesson: {P['lesson']}",
            f"👧 For ages {P.get('ages', '3–8')} · Read-along subtitles (each word lights up) help early readers.",
            f"⏱ {mmss(total)} · 3D animated story in English"]
    ch = P.get("chapters")
    if ch:
        firsts = sorted(ch)
        assert firsts[0] == 1, "the first chapter must start at part 1 (YouTube wants 0:00)"
        desc += ["", "📖 Chapters"] + [f"{mmss(0 if n == 1 else TITLE_SEC + (n - 1) * kt.SECONDS)} {ch[n]}"
                                       for n in firsts]
    desc += ["", P["based_on"]]
    if P.get("th"):
        desc += ["", P["th"]]
    desc += ["", " ".join("#" + h for h in P["hashtags"])]
    desc = "\n".join(desc)
    problems = []
    if len(P["title"]) > 100:
        problems.append(f"title is {len(P['title'])} characters (YouTube max 100)")
    if len(desc) > 5000:
        problems.append(f"description is {len(desc)} characters (max 5000)")
    if tag_chars(P["tags"]) > 500:
        problems.append(f"tags are {tag_chars(P['tags'])} characters (max 500)")
    if any(c in desc + P["title"] for c in "<>"):
        problems.append("YouTube refuses < and > in the title/description")
    video = os.path.join("out", P["video"])
    if not os.path.exists(os.path.join(S.ROOT, video)):
        problems.append(f"{video} not found")
    text = "\n".join([
        "TITLE", P["title"], "", "DESCRIPTION", desc, "", "TAGS", ", ".join(P["tags"]), "", "SETTINGS",
        f"- Video file: {video} (full quality; the _share copy is only for sending around)",
        "- Audience: Yes, it's made for kids (required by YouTube/COPPA for content aimed at children)",
        "- Altered or synthetic content: Yes (AI-generated animation and voices)",
        "- Subtitles: upload out/subs.srt as English captions as well (the burned-in ones stay on the video)",
        "- Category: Education (or Film & Animation) · Language: English · Playlist: Kids Tales",
        f"- Thumbnail idea: {P['thumb']}", ""])
    out = os.path.join(S.ROOT, "out", "youtube.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{slug}: {out}  title {len(P['title'])}/100, tags {tag_chars(P['tags'])}/500, "
          f"description {len(desc)}/5000" + ("  PROBLEMS: " + "; ".join(problems) if problems else "  OK"))
    return S, text


def main(args):
    if args == ["--all"]:
        parts = ["# Kids Tales: post text for every finished story", "",
                 "Copy each block as it is. One file per story is also in `stories/<slug>/out/youtube.txt`.", ""]
        if os.path.exists(FROG):
            parts += ["## 1. The Frog Prince", "", "```", open(FROG, encoding="utf-8").read().strip(), "```", ""]
        k = 2
        for slug in ORDER:
            try:
                S = kt.load(slug)
            except Exception:
                continue
            if not hasattr(S, "POST"):
                continue
            S, text = build(slug)
            parts += [f"## {k}. {S.TITLE}", "", "```", text.strip(), "```", ""]
            k += 1
        dst = os.path.join(ROOT, "POSTS.md")
        with open(dst, "w", encoding="utf-8") as f:
            f.write("\n".join(parts))
        print("->", dst)
    else:
        for slug in args:
            build(slug)


if __name__ == "__main__":
    main(sys.argv[1:])
