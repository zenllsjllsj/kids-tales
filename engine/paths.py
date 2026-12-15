"""Machine-specific paths and limits, read from kids-tales/config.json (written by setup/setup.py).

Every engine script, tool and the dashboard take their paths from here, so the same repo runs on another PC after
`setup\\install.ps1`. A missing key falls back to the default below; see config.example.json for every key.
"""
import json
import os

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(HOME, "config.json")

DEFAULTS = {
    # ComfyUI (portable build): boards (Qwen-Image 2.1), ambience (Stable Audio Open) and music (ACE-Step)
    "comfy_root": r"C:\AI\ComfyUI_windows_portable",       # folder with python_embeded\ and ComfyUI\
    "comfy_server": "http://127.0.0.1:8188",
    "comfy_launcher": "",          # optional .ps1 that starts ComfyUI and forwards extra args; "" = built-in
    # tela (sfumato-ai/tela) and its models
    "tela_dir": r"C:\AI\tela",
    "tela_models": "",             # "" = <tela_dir>\models
    "tela_checkpoint": "",         # "" = <tela_models>\diffusion_models\singularity-v2-dmad-nvfp4.safetensors
    "tela_text_encoder": "",       # "" = <tela_models>\text_encoders\qwen3vl_32b_minimax_h3_int4.safetensors
    "h3_vae_root": "",             # ComfyUI-layout folder with vae\minimax_h3_*.safetensors; "" = <tela_dir>\comfy-models
    # memory limits for one tela part (tuned on 32 GB RAM next to live MT5 terminals; see INSTALL.md)
    "tela_size": "1344x768",
    "tela_cap_gb": 25,
    "tela_vram": "12gb",
    "tela_need_gb": 26.4,
    # AI that writes new story.py files from the dashboard (dashboard/ai_story.py): claude | opencode | ollama | openai
    "ai_backend": "claude",
    "claude_exe": "",
    "claude_model": "opus",        # "" = Claude Code's default (may need usage credits, e.g. Fable 5.2)              # "" = `claude` on PATH, else the Claude desktop app's bundled Claude Code
    "opencode_exe": "",            # "" = `opencode` on PATH
    "opencode_model": "",          # e.g. "ollama/qwen3:14b"; "" = OpenCode's own default
    "ollama_url": "http://127.0.0.1:11434",
    "ollama_model": "qwen3:14b",
    "ollama_ctx": 32768,
    "openai_url": "",              # e.g. http://127.0.0.1:1234 (LM Studio) or a router
    "openai_model": "",
    "openai_key_env": "OPENAI_API_KEY",
    # optional
    "frog_youtube": "",            # episode 1's youtube.txt (kept outside this repo); "" = skip it in POSTS.md
}


def _load():
    cfg = dict(DEFAULTS)
    if os.path.exists(CONFIG):
        with open(CONFIG, encoding="utf-8") as f:
            cfg.update({k: v for k, v in json.load(f).items() if not k.startswith("_")})
    t = cfg["tela_dir"]
    cfg["tela_models"] = cfg["tela_models"] or os.path.join(t, "models")
    cfg["tela_checkpoint"] = cfg["tela_checkpoint"] or os.path.join(
        cfg["tela_models"], "diffusion_models", "singularity-v2-dmad-nvfp4.safetensors")
    cfg["tela_text_encoder"] = cfg["tela_text_encoder"] or os.path.join(
        cfg["tela_models"], "text_encoders", "qwen3vl_32b_minimax_h3_int4.safetensors")
    cfg["h3_vae_root"] = cfg["h3_vae_root"] or os.path.join(t, "comfy-models")
    return cfg


C = _load()
COMFY_ROOT = C["comfy_root"]
COMFY = os.path.join(COMFY_ROOT, "ComfyUI")
COMFY_PYTHON = os.path.join(COMFY_ROOT, "python_embeded", "python.exe")
COMFY_SERVER = C["comfy_server"]
TELA_DIR = C["tela_dir"]
TELA_EXE = os.path.join(TELA_DIR, "bin", "tela.exe")
TELA_MODELS = C["tela_models"]
TELA_CKPT = C["tela_checkpoint"]
TELA_TE = C["tela_text_encoder"]
H3_VAE_ROOT = C["h3_vae_root"]
CAPPED = os.path.join(HOME, "tools", "capped_run.py")
