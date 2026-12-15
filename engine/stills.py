"""Qwen-Image 2.1 stills, 16:9 (copied from the kids-story engine; boards.py uses txt2img with the Turbo model).

Two models (same text encoder + VAE):
  "turbo" (default when the file exists): qwen_image_2.1_turbo_int8_convrot, official 8-step sigma schedule, CFG 1
           (BasicGuider -> no negative prompt; keep "no text" etc. in the positive prompt / style).
  "base":  qwen_image_2.1_int8_convrot, 20 steps, cfg 4 with a negative prompt (proven on the Thai Baan projects).

Batch all stills together before any HunyuanVideo job: loading a video model in between evicts Qwen 2.1
and the next image pays the slow int8_convrot re-initialisation again.
"""
import os
import shutil

from comfy import COMFY, PREFIX, out_path, run

CLIP = "qwen3vl_8b_int8_convrot.safetensors"
VAE = "qwen_image_2.1_vae_bf16.safetensors"
UNET = {"base": "qwen_image_2.1_int8_convrot.safetensors", "turbo": "qwen_image_2.1_turbo_int8_convrot.safetensors"}
# official Qwen-Image-2.1-Turbo 8-step schedule (+ final 0)
TURBO_SIGMAS = "1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0.0"
W, H = 2752, 1536   # Turbo's native 16:9 preset; 1360x768 gave streaky fine detail (grass)

NEGATIVE = ("text, letters, watermark, logo, signature, subtitles, cartoon, anime, illustration, 3d render, cgi, "
            "plastic skin, oversaturated, hdr, extra fingers, deformed hands, extra limbs, duplicate person, "
            "blurry, low quality, jpeg artifacts, camera visible in frame")


def default_model():
    # Turbo is the only Qwen model setup.py downloads; "base" needs qwen_image_2.1_int8_convrot.safetensors
    return os.environ.get("QWEN_MODEL", "turbo")


def _graph_base(prompt, name, seed, w, h, steps, cfg, negative):
    return {
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": UNET["base"], "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": CLIP, "type": "qwen_image", "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": prompt}},
        "neg": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": negative}},
        "lat": {"class_type": "EmptyLatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "samp": {"class_type": "KSampler", "inputs": {"model": ["unet", 0], "seed": seed, "steps": steps, "cfg": cfg,
                 "sampler_name": "euler", "scheduler": "simple", "positive": ["pos", 0], "negative": ["neg", 0],
                 "latent_image": ["lat", 0], "denoise": 1.0}},
        "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["samp", 0], "vae": ["vae", 0]}},
        "save": {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": f"{PREFIX}/stills/{name}"}},
    }


def _graph_turbo(prompt, name, seed, w, h):
    return {
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": UNET["turbo"], "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": CLIP, "type": "qwen_image", "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": prompt}},
        "guider": {"class_type": "BasicGuider", "inputs": {"model": ["unet", 0], "conditioning": ["pos", 0]}},
        "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "sigmas": {"class_type": "ManualSigmas", "inputs": {"sigmas": TURBO_SIGMAS}},
        "lat": {"class_type": "EmptyLatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "samp": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guider", 0],
                 "sampler": ["sampler", 0], "sigmas": ["sigmas", 0], "latent_image": ["lat", 0]}},
        "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["samp", 0], "vae": ["vae", 0]}},
        "save": {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": f"{PREFIX}/stills/{name}"}},
    }


def txt2img(prompt, dst, seed=1, w=W, h=H, steps=20, cfg=4.0, negative=NEGATIVE, model=None):
    """render one still to dst (png). Skips when dst already exists."""
    if os.path.exists(dst):
        print(f"  {os.path.basename(dst)}: exists, skip")
        return dst
    model = model or default_model()
    name = os.path.splitext(os.path.basename(dst))[0]
    g = _graph_turbo(prompt, name, seed, w, h) if model == "turbo" else _graph_base(prompt, name, seed, w, h, steps, cfg, negative)
    outs = run(g, label=f"{name} [{model}]")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy(out_path(outs["save"]["images"][0]), dst)
    return dst
