"""Write stories/<slug>/storyboard.md from story.py (cast table, every part with its line, music, tela risk notes).

  python storyboard_md.py <slug> [<slug> ...]
A story may define RISK = ["...", ...] and NOTE = "..." for the header.
"""
import sys

import kt


def write(slug):
    S = kt.load(slug)
    voice = {}
    for p, w, t in S.LINES:
        if w != "N":
            voice.setdefault(w.lower(), f"{w} {S.VOICES[w][0]}")
    n_parts = len(S.PARTS)
    mins = (3.5 + n_parts * kt.SECONDS + 4.5) / 60
    L = [f"# {S.TITLE} — {n_parts} parts × {kt.SECONDS:g} s ≈ {int(mins)}:{round(mins % 1 * 60):02d}", ""]
    if getattr(S, "NOTE", ""):
        L += [S.NOTE, ""]
    L += [f"Moral: **{S.MORAL}**", "", "## Cast", "| key | who | voice |", "|---|---|---|"]
    for k, d in S.DESC.items():
        L.append(f"| {k} | {d} | {voice.get(k, '— (no lines)')} |")
    L += ["", "Narrator: en-GB-SoniaNeural (series narrator).", "", "## Parts", "| # | who | scene | line |",
          "|---|---|---|---|"]
    for n in sorted(S.PARTS):
        p = S.PARTS[n]
        ln = " / ".join(f"{w}: {t}" for q, w, t in S.LINES if q == n)
        L.append(f"| {n} | {', '.join(p['who']) or '—'} | {p['summary']} | {ln} |")
    at = getattr(S, "MUSIC_AT", None)
    if at:
        L += ["", "## Music", ", ".join(f"{k} from part {v}" for k, v in at.items())]
    if getattr(S, "RISK", None):
        L += ["", "## tela risk (probe these first)"] + [f"- {r}" for r in S.RISK]
    open(S.ROOT + "/storyboard.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"{slug}: storyboard.md, {len(L)} lines")


if __name__ == "__main__":
    for s in sys.argv[1:]:
        write(s)
