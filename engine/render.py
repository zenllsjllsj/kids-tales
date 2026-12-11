"""Drive LongMai MiniMax Studio V3.3.1 (Cartoon Kids preset) for one story, one 8 s part at a time.

  python render.py <slug> stage1 <n | 1,2,3 | all> [seed]   -> Stage 1 preview(s) 864x480 + qc/pNN_s1.jpg
  python render.py <slug> stage2 <n | 1,2,3 | all>          -> upscale the newest saved Stage 1 to 1952x1088 24 fps
Stage 2 runs with the ⚡ fast path OFF by default: Smart App Control blocks H3-Optimizations' native DLL that the
fast Stage 2 sparse attention needs (FAST=1 to force it on). Stage 1 keeps ⚡ on (core nodes only).
"""
import json
import os
import shutil
import sys

import kt

INPUT = os.path.join(kt.COMFY, "input", "kids_tales")


def prompt(S, n):
    p = S.PARTS[n]
    new = p.get("desc", {})  # {who: description with NEW clothes} for an outfit change (elves-shoemaker gift)
    subj = "\n".join(f"<Subject {i + 1}> is {new.get(c, S.DESC[c])}. " +
                     (f"<Subject {i + 1}> has exactly the same face, hair and size as <Picture {i + 1}>, but now "
                      f"wears the new clothes described here." if c in new else
                      f"<Subject {i + 1}> looks exactly like <Picture {i + 1}>.")
                     for i, c in enumerate(p["who"]))
    keep = ", ".join(f"<Subject {i + 1}>'s face, colours and outfit" for i in range(len(p["who"])))
    speech = "Only the lines written in quotes are spoken." if p.get("cues") else "Nobody speaks in this clip."
    k = len(p["who"])
    # H3 twinned the big character in close two-shots (tortoise-hare p14, lion-mouse p13): say it outright
    cast = ("Only this one main character is in the scene; never show a second copy of <Subject 1>." if k == 1 else
            f"Only these {k} main characters are in the scene, each appearing once; never show a second copy of "
            f"any of them.")
    retention = p.get("retention") or (f"Keep {keep} exactly the same for the whole clip. {cast}" if k
                                       else "Keep the place, light and colours consistent for the whole clip.")
    return (f"subject_definitions:\n{subj}\n\n"
            f"summary:\n[reference generation] {kt.STYLE_H3}. {p['summary']}\n\n"
            f"retention_analysis:\n{retention}\n\n"
            f"detailed_description:\n{kt.shot_text(S, n)} {speech}\n\n"
            f"overall_soundscape:\n{p['sound']}\n\n"
            f"non_diegetic_music:\nnone")


def stage_input(S, src, sub):
    d = os.path.join(INPUT, S.SLUG, sub)
    os.makedirs(d, exist_ok=True)
    shutil.copy(src, os.path.join(d, os.path.basename(src)))
    return f"kids_tales/{S.SLUG}/{sub}/{os.path.basename(src)}"


def dialogue_track(S, n, cues):
    """8 s mono wav with each (start_s, wav) line placed at its time; silence elsewhere"""
    dst = os.path.join(S.ROOT, "audio", "tracks", f"p{n:02d}_dialogue.wav")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    ins = sum([["-i", w] for _, w in cues], [])
    fc = "".join(f"[{i}]adelay={int(t * 1000)}:all=1[d{i}];" for i, (t, _) in enumerate(cues))
    fc += "".join(f"[d{i}]" for i in range(len(cues))) + f"amix=inputs={len(cues)}:normalize=0,apad=whole_dur={kt.SECONDS}"
    kt.ff([*ins, "-filter_complex", fc, "-t", str(kt.SECONDS), "-ar", "48000", "-ac", "1", dst])
    return dst


def build(S, stage, n, seed=None):
    p = S.PARTS[n]
    g = json.load(open(os.path.join(kt.TEMPLATES, f"template_stage{stage}.json"), encoding="utf-8"))
    media = [{"kind": "picture", "name": f"{c}.png",
              "file": stage_input(S, os.path.join(S.ROOT, "boards", f"{c}.png"), "refs")} for c in p["who"]]
    force = bool(p.get("cues"))
    if force:
        track = dialogue_track(S, n, [(t, os.path.join(S.ROOT, "audio", "lines", w)) for t, w, _ in kt.cues(S, n)])
        media.append({"kind": "audio", "name": os.path.basename(track), "file": stage_input(S, track, "audio")})
    g["10"]["inputs"]["media_state"] = json.dumps(media)
    g["13"]["inputs"]["prompt"] = prompt(S, n)
    g["45"]["inputs"]["seed"] = int(seed if seed is not None else p.get("seed", 1000 + n))
    g["169"]["inputs"]["seed"] = 444
    g["500:15"]["inputs"]["value"] = kt.SECONDS
    g["500:175"]["inputs"]["value"] = force          # 🎤 Force Audio: lips follow <Audio 1>
    g["500:46"]["inputs"]["value"] = 0
    g["500:173"]["inputs"]["value"] = False          # no RIFE 48 fps (runs out of RAM on 32 GB); 24 fps is final
    g["500:177"]["inputs"]["value"] = os.environ.get("FAST", "1" if stage == 1 else "0") == "1"
    g["500:61"]["inputs"]["label"] = f"{S.SHORT}_p{n:02d}"
    g["500:90"]["inputs"]["folder"] = f"kids_tales/{S.SLUG}"
    if stage == 2:
        mine = sorted((f for f in os.listdir(kt.LATENTS) if f.startswith(f"{S.SHORT}_p{n:02d}_")),
                      key=lambda f: os.path.getmtime(os.path.join(kt.LATENTS, f)))
        if not mine:
            raise RuntimeError(f"no saved Stage 1 for part {n}")
        g["500:63"]["inputs"]["latent_file"] = os.path.join(kt.LATENTS, mine[-1])
    return g


def qc_sheet(S, mp4, n, stage):
    d = os.path.join(S.ROOT, "qc")
    os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, f"p{n:02d}_s{stage}.jpg")
    kt.ff(["-i", mp4, "-vf", "fps=2,scale=480:-1,tile=4x4", "-frames:v", "1", dst])
    return dst


def render_one(S, stage, n, seed=None):
    if stage == 2:  # 32 GB RAM: Stage 2's VAE decode can exhaust memory; a fresh ComfyUI per part avoids it
        kt.restart_comfy() if os.environ.get("RESTART", "1") == "1" else kt.free()
    outs = kt.run(build(S, stage, n, seed), f"part {n} stage {stage}")
    mp4s = [os.path.join(kt.OUTPUT, i.get("subfolder", ""), i["filename"])
            for v in outs.values() for i in v.get("images", []) + v.get("gifs", []) + v.get("videos", [])
            if isinstance(i, dict) and str(i.get("filename", "")).endswith(".mp4")]
    for m in mp4s:
        print("OUT", m, flush=True)
    if mp4s:
        try:  # the clip is saved; a failed contact sheet (low memory) must not stop the batch
            print("QC ", qc_sheet(S, mp4s[-1], n, stage), flush=True)
        except SystemExit as e:
            print(f"QC sheet failed for part {n} (clip is fine): {str(e)[:200]}", flush=True)


def main():
    S = kt.load(sys.argv[1])
    stage = int(sys.argv[2].replace("stage", ""))
    parts = sorted(S.PARTS) if sys.argv[3] == "all" else [int(x) for x in sys.argv[3].split(",")]
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else None
    every = int(os.environ.get("RESTART_EVERY", "2"))   # Stage 2: fresh ComfyUI every N parts (memory)
    since = 99  # parts done since the last restart
    if stage == 1 and os.environ.get("RESTART", "1") == "1":
        # a full-mode ComfyUI keeps the 20 GB H3 model in pinned RAM: with the user's apps that crashed Windows
        # commit (2026-11-20, lion-mouse) -> start Stage 1 batches on a lean --fast-disk server
        kt.restart_comfy()
    for n in parts:
        # Stage 2 on 32 GB can hit the Windows commit limit and kill ComfyUI mid-part (kt.run notices within a
        # minute): restart and retry that part, up to 3 tries
        tries = 3
        for attempt in range(1, tries + 1):
            if stage == 1 and attempt > 1:
                kt.restart_comfy()
            if stage == 2:
                restart = since >= every or attempt > 1
                os.environ["RESTART"] = "1" if restart else "0"
                if restart:
                    since = 0
            try:
                render_one(S, stage, n, seed)
                since += 1
                break
            except Exception as e:  # keep going; report at the end
                print(f"FAIL part {n} stage {stage} try {attempt}/{tries}: {e}", flush=True)
                since = 99


if __name__ == "__main__":
    main()
