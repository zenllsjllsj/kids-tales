"""Voice lines (edge-tts + ffmpeg rubberband) and word timings for one story.

  python voices.py <slug>   -> stories/<slug>/audio/lines/pNN_k_who.wav, words.json, ../voice_samples.wav
Same voice settings every time = the same character voice in every scene. ~2.5 words/s suits ages 3-8.
"""
import asyncio
import json
import os
import subprocess
import sys

import edge_tts

import kt


async def say(S, who, text, dst):
    voice, rate, pitch, post = S.VOICES[who]
    mp3 = dst[:-4] + ".mp3"
    await edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(mp3)
    af = (f"{post},silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
          "silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-16:TP=-1.5:LRA=11")
    kt.ff(["-i", mp3, "-af", af, "-ar", "48000", "-ac", "1", dst])
    os.remove(mp3)


async def timings(S, who, text):
    """word starts inside the trimmed wav = boundary offset - first word offset (rubberband keeps timing)"""
    voice, rate, pitch, _ = S.VOICES[who]
    words = []
    async for c in edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary").stream():
        if c["type"] == "WordBoundary":
            words.append((c["offset"] / 1e7, (c["offset"] + c["duration"]) / 1e7, c["text"]))
    t0 = words[0][0]
    return [[round(a - t0, 3), round(b - t0, 3), w] for a, b, w in words]


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


async def main(slug):
    S = kt.load(slug)
    out = os.path.join(S.ROOT, "audio", "lines")
    os.makedirs(out, exist_ok=True)
    words_path = os.path.join(out, "words.json")
    words = json.load(open(words_path, encoding="utf-8")) if os.path.exists(words_path) else {}
    firsts = {}
    for part, who, text, name in kt.line_files(S):
        dst = os.path.join(out, name)
        if not os.path.exists(dst) or words.get(name, {}).get("text") != text:
            await say(S, who, text, dst)
            words[name] = {"who": who, "text": text, "words": await timings(S, who, text)}
        firsts.setdefault(who, dst)
        d = duration(dst)
        print(f"{name:22s} {d:4.1f}s {len(text.split()) / d:3.1f} w/s  {text}")
    json.dump(words, open(words_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    order = list(firsts.values())
    ins = sum([["-i", f] for f in order], [])
    fc = "".join(f"[{i}]apad=pad_dur=0.6[a{i}];" for i in range(len(order))) + \
         "".join(f"[a{i}]" for i in range(len(order))) + f"concat=n={len(order)}:v=0:a=1"
    sample = os.path.join(S.ROOT, "audio", "voice_samples.wav")
    kt.ff([*ins, "-filter_complex", fc, sample])
    print("samples:", " -> ".join(firsts), "|", sample)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
