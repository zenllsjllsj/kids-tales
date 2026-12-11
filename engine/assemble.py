"""Final edit for one story: title card + parts + THE END card, narrator VO, ambience, spot SFX, ducked music
and word-by-word English subtitles (speaker colours). 1920x1080, 24 fps, ~-14 LUFS (YouTube).

  python assemble.py <slug>                  -> stories/<slug>/out/<OUT_NAME>.mp4 (+ .ass, subs.srt)
  SOURCE=preview python assemble.py <slug>   -> <OUT_NAME>_preview.mp4 from the Stage 1 clips (864x480)
"""
import glob
import json
import os
import re
import subprocess
import sys

import kt

TITLE_SEC, END_SEC, SEC = 3.5, 4.5, kt.SECONDS
SOURCE = os.environ.get("SOURCE", "final")   # final | preview | tela (stories/<slug>/tela/pNN_<TELA_TAG>.mp4)
PREVIEW = SOURCE == "preview"
TELA_TAG = os.environ.get("TELA_TAG", "t768")


def loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


class Edit:
    def __init__(self, S):
        self.S = S
        self.n_parts = max(S.PARTS)
        base = os.path.join(kt.OUTPUT, "kids_tales", S.SLUG)
        self.clips_dir, self.pat = ((os.path.join(base, "stage1"), "_preview") if PREVIEW
                                    else (os.path.join(base, "final"), "_24fps"))
        self.lines_dir = os.path.join(S.ROOT, "audio", "lines")
        self.sfx_dir = os.path.join(S.ROOT, "audio", "sfx")
        self.music = os.path.join(S.ROOT, "audio", "music", "theme.flac")
        self.out = os.path.join(S.ROOT, "out")
        self.work = os.path.join(self.out, "work")

    def clip(self, n):
        if SOURCE == "tela":
            p = os.path.join(self.S.ROOT, "tela", f"p{n:02d}_{TELA_TAG}.mp4")
            if not os.path.exists(p):
                raise SystemExit(f"part {n}: no tela clip {p}")
            return p
        c = sorted(glob.glob(os.path.join(self.clips_dir, f"{self.S.SHORT}_p{n:02d}_*{self.pat}*.mp4")),
                   key=os.path.getmtime)
        if not c:
            raise SystemExit(f"part {n}: no clip in {self.clips_dir}")
        return c[-1]

    def start(self, n):
        return TITLE_SEC + (n - 1) * SEC

    def all_lines(self):
        """[(part, who, wav, abs_start)] in story order"""
        out = []
        for part, who, text, wav in kt.line_files(self.S):
            t = kt.narr_at(self.S, part) if who == "N" else {w: a for a, w, _ in kt.cues(self.S, part)}[wav]
            out.append((part, who, wav, self.start(part) + t))
        return out

    # ---------------- subtitles
    def subtitles(self, path):
        S = self.S
        words = json.load(open(os.path.join(self.lines_dir, "words.json"), encoding="utf-8"))
        head = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 0", "",
                "[V4+ Styles]",
                "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
                "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, "
                "MarginL, MarginR, MarginV, Encoding"]
        for who, col in S.COLOR.items():  # Primary = word already spoken (speaker colour), Secondary = still to come
            head.append(f"Style: {who},Comic Sans MS,74,{col},&H00FFFFFF,&H00301808,&H78000000,1,0,0,0,100,100,0,0,1,6,3,2,140,140,64,1")
        head += ["Style: Title,Comic Sans MS,140,&H00FFFFFF,&H00FFFFFF,&H00503010,&H78000000,1,0,0,0,100,100,2,0,1,9,5,5,80,80,0,1",
                 "Style: Small,Comic Sans MS,62,&H0000D7FF,&H00FFFFFF,&H00301808,&H78000000,1,0,0,0,100,100,0,0,1,5,3,5,80,80,0,1",
                 "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
        T = TITLE_SEC
        ev = [f"Dialogue: 0,{_ass(0.3)},{_ass(T - 0.2)},Title,,0,0,0,,{{\\fad(400,300)\\pos(960,470)}}{S.TITLE}",
              f"Dialogue: 0,{_ass(0.8)},{_ass(T - 0.2)},Small,,0,0,0,,{{\\fad(400,300)\\pos(960,650)}}{S.SUBTITLE}"]
        srt, lines = [], self.all_lines()
        for j, (part, who, wav, t0) in enumerate(lines):
            w = words[wav]["words"]
            t1 = t0 + w[-1][1] + 0.6
            if j + 1 < len(lines):  # never two subtitles on screen at once
                t1 = min(t1, lines[j + 1][3] - 0.2)
            kar = ""
            for i, (a, b, word) in enumerate(w):
                nxt = w[i + 1][0] if i + 1 < len(w) else b
                kar += f"{{\\k{max(1, round((nxt - a) * 100))}}}{word} "
            kar = _punctuate(kar.strip(), words[wav]["text"])
            ev.append(f"Dialogue: 0,{_ass(t0 - 0.15)},{_ass(t1)},{who},,0,0,0,,{kar}")
            srt.append(f"{j + 1}\n{_srt(t0 - 0.15)} --> {_srt(t1)}\n{words[wav]['text']}\n")
        e0 = self.start(self.n_parts) + SEC
        ev += [f"Dialogue: 0,{_ass(e0 + 0.3)},{_ass(e0 + END_SEC)},Title,,0,0,0,,{{\\fad(500,400)\\pos(960,450)}}The End",
               f"Dialogue: 0,{_ass(e0 + 1.0)},{_ass(e0 + END_SEC)},Small,,0,0,0,,{{\\fad(500,400)\\pos(960,640)}}{S.MORAL}"]
        open(path, "w", encoding="utf-8").write("\n".join(head + ev) + "\n")
        open(os.path.join(self.out, "subs.srt"), "w", encoding="utf-8").write("\n".join(srt))

    # ---------------- picture
    def video(self, path, ass_name):
        W = self.work
        kt.ff(["-i", self.clip(1), "-frames:v", "1", os.path.join(W, "first.png")])
        kt.ff(["-sseof", "-0.1", "-i", self.clip(self.n_parts), "-frames:v", "1", "-update", "1", os.path.join(W, "last.png")])
        cards = []
        for name, png, dur in (("title", "first.png", TITLE_SEC), ("end", "last.png", END_SEC)):
            dst = os.path.join(W, f"{name}.mp4")
            kt.ff(["-loop", "1", "-i", os.path.join(W, png), "-vf",
                   f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,zoompan=z='min(zoom+0.0006,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                   f"d={int(dur * 24)}:s=1920x1080:fps=24,eq=brightness=-0.04:saturation=1.05,format=yuv420p",
                   "-t", str(dur), "-c:v", "libx264", "-crf", "16", dst])
            cards.append(dst)
        seq = [cards[0]] + [self.clip(n) for n in range(1, self.n_parts + 1)] + [cards[1]]
        ins = sum([["-i", s] for s in seq], [])
        # tela 1344x768 is 1.75:1 -> fill 1920x1080 and crop 8 px top/bottom instead of stretching 1.6 %
        fit = ("scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080"
               if SOURCE == "tela" else "scale=1920:1080:flags=lanczos")
        fc = "".join(f"[{i}:v]{fit},fps=24,setsar=1,format=yuv420p[v{i}];" for i in range(len(seq)))
        fc += "".join(f"[v{i}]" for i in range(len(seq))) + f"concat=n={len(seq)}:v=1:a=0[cat];[cat]subtitles={ass_name}:fontsdir=fonts[vo]"
        kt.ff([*ins, "-filter_complex", fc, "-map", "[vo]", "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-an", path])

    # ---------------- sound
    def audio(self, path):
        S, total = self.S, TITLE_SEC + self.n_parts * SEC + END_SEC
        ins, voice, amb = [], [], []

        def add(src, at, gain_db, bus, dur=None):
            ins.extend(["-i", src])
            i = len(ins) // 2 - 1
            cut = f"atrim=0:{dur},afade=t=in:d=0.25,afade=t=out:st={dur - 0.3}:d=0.3," if dur else ""
            bus.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,{cut}volume={gain_db:.2f}dB,"
                       f"adelay={int(at * 1000)}:all=1[s{i}]")

        for n in range(1, self.n_parts + 1):
            c = self.clip(n)
            if S.PARTS[n].get("cues"):           # clip audio = our dialogue track
                add(c, self.start(n), 0.0, voice, SEC)
            if n in S.BEDS:                      # our ambience bed instead of H3's
                bed = os.path.join(self.sfx_dir, S.BEDS[n] + ".flac")
                add(bed, self.start(n), min(-26 - loudness(bed), 18.0), amb, SEC)
            else:                                # H3 ambience of the scene
                add(c, self.start(n), -24 - loudness(c), amb, SEC)
            for name, t in S.SPOT.get(n, []):
                s = os.path.join(self.sfx_dir, name + ".flac")
                add(s, self.start(n) + t, -20 - loudness(s), amb)
        for part, who, wav, t0 in self.all_lines():
            if who == "N":
                add(os.path.join(self.lines_dir, wav), t0, 0.0, voice)
        # music: one theme.flac for the whole film, or (long stories) MUSIC_AT = {name: first part}, pieces
        # crossfaded 3 s at each start because one ACE-Step piece is at most 240 s
        at = getattr(S, "MUSIC_AT", None) or {"theme": 1}
        order = sorted(at, key=at.get)
        starts = [0.0 if at[m] == 1 else self.start(at[m]) for m in order] + [total]
        mus = []
        for k, m in enumerate(order):
            src = os.path.join(S.ROOT, "audio", "music", m + ".flac")
            t0, t1 = starts[k], min(total, starts[k + 1] + 3.0)
            dur = t1 - t0
            have = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", src], capture_output=True, text=True).stdout.strip() or 0)
            if have < dur:
                print(f"WARNING music {m}: {have:.0f} s but its slot is {dur:.0f} s -> silence at the end of it")
            ins.extend(["-i", src])
            mi = len(ins) // 2 - 1
            fin = 1.5 if k == 0 else 3.0
            mus.append(f"[{mi}:a]aresample=48000,aformat=channel_layouts=stereo,volume={-27 - loudness(src):.2f}dB,"
                       f"atrim=0:{dur},afade=t=in:d={fin},afade=t=out:st={dur - 3}:d=3,"
                       f"adelay={int(t0 * 1000)}:all=1[m{k}]")
        vl = [x.split("[")[-1].rstrip("]") for x in voice]
        al = [x.split("[")[-1].rstrip("]") for x in amb]
        fc = ";".join(voice + amb + mus)
        fc += (";" + "".join(f"[m{k}]" for k in range(len(mus))) +
               f"amix=inputs={len(mus)}:normalize=0,apad=whole_dur={total},atrim=0:{total}[mus]")
        fc += ";" + "".join(f"[{x}]" for x in vl) + f"amix=inputs={len(vl)}:normalize=0,apad=whole_dur={total}[vox]"
        fc += ";[vox]asplit=3[vox1][vkey1][vkey2]"
        fc += ";[mus][vkey1]sidechaincompress=threshold=0.03:ratio=6:attack=30:release=600[mduck]"
        fc += ";" + "".join(f"[{x}]" for x in al) + f"amix=inputs={len(al)}:normalize=0,apad=whole_dur={total}[ambm]"
        fc += ";[ambm][vkey2]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=500[aduck]"
        fc += f";[vox1][aduck][mduck]amix=inputs=3:normalize=0,atrim=0:{total},loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        script = os.path.join(self.work, "audio_filter.txt")
        open(script, "w", encoding="utf-8").write(fc)
        kt.ff([*ins, "-/filter_complex", script, "-map", "[aout]", "-ar", "48000", "-c:a", "pcm_s16le", path])

    def run(self):
        os.makedirs(os.path.join(self.work, "fonts"), exist_ok=True)
        for f in ("comicbd.ttf", "comic.ttf"):
            if not os.path.exists(os.path.join(self.work, "fonts", f)):
                subprocess.run(["cmd", "/c", "copy", "/y", os.path.join(r"C:\Windows\Fonts", f),
                                os.path.join(self.work, "fonts")], capture_output=True)
        os.chdir(self.work)  # the subtitles filter needs relative paths (drive colons break filter parsing)
        ass = f"{self.S.OUT_NAME}.ass"
        self.subtitles(os.path.join(self.work, ass))
        v, a = os.path.join(self.work, "video.mp4"), os.path.join(self.work, "mix.wav")
        self.video(v, ass)
        self.audio(a)
        out = os.path.join(self.out, f"{self.S.OUT_NAME}{'_preview' if PREVIEW else '_tela' if SOURCE == 'tela' else ''}.mp4")
        kt.ff(["-i", v, "-i", a, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
               "-movflags", "+faststart", "-shortest", out])
        print("->", out)


def _ass(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def _srt(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def _punctuate(kar, text):
    """re-attach punctuation from the script text to the karaoke words, in order (WordBoundary drops it)"""
    toks, out, ti = text.split(), [], 0
    for p in re.split(r"(\{\\k\d+\})", kar):
        if p.startswith("{\\k") or not p.strip():
            out.append(p)
        elif ti < len(toks):
            out.append(toks[ti] + " ")
            ti += 1
    return "".join(out).strip()


if __name__ == "__main__":
    Edit(kt.load(sys.argv[1])).run()
