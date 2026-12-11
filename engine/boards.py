"""Character reference boards (Qwen-Image 2.1 Turbo, via the kids-story engine's stills.py).

  python boards.py <slug>               -> stories/<slug>/boards/<char>_s<seed>.png + contact.jpg (3 seeds each)
  python boards.py <slug> pick zip=23 toby=11 ...   -> copies the picks to boards/<char>.png (the H3 references);
                                                       zip=1..3 = the numbers on boards/choices.jpg
  python boards.py <slug> sheet                      -> only rebuild boards/choices.jpg
Run with no H3 job queued (different model family).
"""
import os
import shutil
import sys

import kt

sys.path.insert(0, r"F:\EA Gold\kids-story\engine")
import comfy  # noqa: E402
import stills  # noqa: E402

W, H = 1792, 2304  # 3:4 portrait, ~4 MP (Turbo looks streaky well below its native size)


def make(S):
    comfy.PREFIX = stills.PREFIX = f"kids_tales/{S.SLUG}"
    out = os.path.join(S.ROOT, "boards")
    os.makedirs(out, exist_ok=True)
    for name, desc in S.BOARDS.items():
        for s in S.BOARD_SEEDS:
            stills.txt2img(f"{desc} {kt.STYLE_BOARD}", os.path.join(out, f"{name}_s{s}.png"), seed=s, w=W, h=H,
                           model="turbo")
    rows = []
    for name in S.BOARDS:
        row = os.path.join(out, f"_row_{name}.jpg")
        ins = sum([["-i", os.path.join(out, f"{name}_s{s}.png")] for s in S.BOARD_SEEDS], [])
        n = len(S.BOARD_SEEDS)
        kt.ff([*ins, "-filter_complex", "".join(f"[{i}]scale=420:-1[v{i}];" for i in range(n)) +
               "".join(f"[v{i}]" for i in range(n)) + f"hstack={n}", row])
        rows.append(row)
    ins = sum([["-i", r] for r in rows], [])
    kt.ff([*ins, "-filter_complex", "".join(f"[{i}]" for i in range(len(rows))) + f"vstack={len(rows)}",
           os.path.join(out, "contact.jpg")])
    for r in rows:
        os.remove(r)
    print("contact sheet:", os.path.join(out, "contact.jpg"))
    choice_sheet(S)


def label(S, key):
    """'Cosmo (cat)' from DESC 'Cosmo, a chubby ...'; plain 'Hen' when DESC starts with no short name"""
    head = S.DESC.get(key, "").split(",")[0].strip()
    if not head or len(head) > 22:
        return key.capitalize()
    return head if key in head.lower().replace(".", "").replace(" ", "") else f"{head} ({key})"


def resolve(S, who):
    """board key from what the user typed: the key, the sheet label, or its first word ('cosmo', 'mrs. hobb')"""
    who = who.lower().strip()
    if who in S.BOARDS:
        return who
    for k in S.BOARDS:
        head = label(S, k).lower()
        if who in (head, head.split(" (")[0], head.split()[0]):
            return k
    raise SystemExit(f"no character '{who}' in {list(S.BOARDS)}")


def choice_sheet(S):
    """boards/choices.jpg: one row per character, a white name bar above it and 1/2/3 under each candidate
    (the user answers e.g. "Leo 2, Mimi 1"; pick accepts those numbers)"""
    from PIL import Image, ImageDraw, ImageFont
    out = os.path.join(S.ROOT, "boards")
    tw, th, bar, lab = 420, 540, 64, 56
    big = ImageFont.truetype(r"C:\Windows\Fonts\comicbd.ttf", 40)
    n = len(S.BOARD_SEEDS)
    sheet = Image.new("RGB", (tw * n, (bar + th + lab) * len(S.BOARDS)), "white")
    d = ImageDraw.Draw(sheet)
    for r, name in enumerate(S.BOARDS):
        y = r * (bar + th + lab)
        d.rectangle([0, y, tw * n, y + bar], fill=(40, 40, 60))
        d.text((tw * n // 2, y + bar // 2), label(S, name), font=big, fill="white", anchor="mm")
        for i, s in enumerate(S.BOARD_SEEDS):
            im = Image.open(os.path.join(out, f"{name}_s{s}.png")).convert("RGB").resize((tw, th))
            sheet.paste(im, (i * tw, y + bar))
            d.text((i * tw + tw // 2, y + bar + th + lab // 2), str(i + 1), font=big, fill=(40, 40, 60), anchor="mm")
    sheet.save(os.path.join(out, "choices.jpg"), quality=90)
    print("choice sheet:", os.path.join(out, "choices.jpg"))


def pick(S, choices):
    out = os.path.join(S.ROOT, "boards")
    for c in choices:
        name, seed = c.split("=")
        name = resolve(S, name)
        if int(seed) <= len(S.BOARD_SEEDS):  # "leo=2" = the 2nd candidate on choices.jpg
            seed = S.BOARD_SEEDS[int(seed) - 1]
        shutil.copy(os.path.join(out, f"{name}_s{seed}.png"), os.path.join(out, f"{name}.png"))
    names = list(S.BOARDS)
    ins = sum([["-i", os.path.join(out, f"{n}.png")] for n in names], [])
    kt.ff([*ins, "-filter_complex", "".join(f"[{i}]scale=480:-1[v{i}];" for i in range(len(names))) +
           "".join(f"[v{i}]" for i in range(len(names))) + f"hstack={len(names)}", os.path.join(out, "cast.jpg")])
    print("cast:", os.path.join(out, "cast.jpg"))


if __name__ == "__main__":
    S = kt.load(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == "pick":
        pick(S, sys.argv[3:])
    elif len(sys.argv) > 2 and sys.argv[2] == "sheet":
        choice_sheet(S)
    else:
        make(S)
