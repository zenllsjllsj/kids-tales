"""Ambience beds + sound effects (Stable Audio Open 1.0) and the music bed (ACE-Step v1 3.5B) for one story.

  python audio_gen.py <slug>   -> stories/<slug>/audio/sfx/<name>.flac, audio/music/theme.flac (skips existing)
Run only when no H3 job is queued (different model family; ComfyUI shares RAM between them).
"""
import os
import shutil
import sys

import kt

NEG = "music, melody, singing, speech, voice, talking, low quality, distorted"
MUSIC_NEG = "vocals, singing, lyrics, choir, harsh, distorted, noise, electric guitar, heavy drums"


def out_file(outs):
    item = outs["save"]["audio"][0]
    return os.path.join(kt.OUTPUT, item.get("subfolder", ""), item["filename"])


def sfx_graph(prefix, seconds, prompt, seed):
    return {
        "ckpt": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "stable-audio-open-1.0.safetensors"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "t5_base.safetensors", "type": "stable_audio", "device": "default"}},
        "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": prompt}},
        "neg": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": NEG}},
        "lat": {"class_type": "EmptyLatentAudio", "inputs": {"seconds": seconds, "batch_size": 1}},
        "samp": {"class_type": "KSampler", "inputs": {"model": ["ckpt", 0], "seed": seed, "steps": 50, "cfg": 4.98,
                 "sampler_name": "dpmpp_3m_sde_gpu", "scheduler": "exponential", "positive": ["pos", 0],
                 "negative": ["neg", 0], "latent_image": ["lat", 0], "denoise": 1.0}},
        "dec": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["samp", 0], "vae": ["ckpt", 2]}},
        "save": {"class_type": "SaveAudio", "inputs": {"audio": ["dec", 0], "filename_prefix": prefix}},
    }


def music_graph(prefix, seconds, tags, seed):
    return {
        "load": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "ace_step_v1_3.5b.safetensors"}},
        "pos": {"class_type": "TextEncodeAceStepAudio", "inputs": {"clip": ["load", 1], "tags": tags, "lyrics": "", "lyrics_strength": 1.0}},
        "neg": {"class_type": "TextEncodeAceStepAudio", "inputs": {"clip": ["load", 1], "tags": MUSIC_NEG, "lyrics": "", "lyrics_strength": 1.0}},
        "lat": {"class_type": "EmptyAceStepLatentAudio", "inputs": {"seconds": seconds, "batch_size": 1}},
        "samp": {"class_type": "KSampler", "inputs": {"model": ["load", 0], "seed": seed, "steps": 30, "cfg": 5.0,
                 "sampler_name": "euler", "scheduler": "simple", "positive": ["pos", 0], "negative": ["neg", 0],
                 "latent_image": ["lat", 0], "denoise": 1.0}},
        "dec": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["samp", 0], "vae": ["load", 2]}},
        "save": {"class_type": "SaveAudio", "inputs": {"audio": ["dec", 0], "filename_prefix": prefix}},
    }


def main(slug):
    S = kt.load(slug)
    sfx_dir, music_dir = os.path.join(S.ROOT, "audio", "sfx"), os.path.join(S.ROOT, "audio", "music")
    os.makedirs(sfx_dir, exist_ok=True)
    os.makedirs(music_dir, exist_ok=True)
    todo = [n for n in S.SFX if not os.path.exists(os.path.join(sfx_dir, f"{n}.flac"))] +            [n for n in S.MUSIC if not os.path.exists(os.path.join(music_dir, f"{n}.flac"))]
    if todo and os.environ.get("RESTART", "1") == "1":
        # straight after an H3 batch, loading Stable Audio on top crashed Windows commit (2026-11-20): fresh server
        kt.restart_comfy()
    for name, (sec, prompt) in S.SFX.items():
        dst = os.path.join(sfx_dir, f"{name}.flac")
        if not os.path.exists(dst):
            g = sfx_graph(f"kids_tales/{slug}/sfx_{name}", sec, prompt, 7)
            shutil.copy(out_file(kt.run(g, f"sfx {name}")), dst)
    for name, (sec, tags) in S.MUSIC.items():
        dst = os.path.join(music_dir, f"{name}.flac")
        if not os.path.exists(dst):
            g = music_graph(f"kids_tales/{slug}/music_{name}", sec, tags, 21)
            shutil.copy(out_file(kt.run(g, f"music {name}")), dst)


if __name__ == "__main__":
    main(sys.argv[1])
