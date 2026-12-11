param([string]$Name = "lily_tela_nvfp4", [int]$Frames = 124, [string]$Size = "864x480", [double]$CapGB = 24, [string]$Vram = "12gb")
# One tela render with the baked v2+DMAD NVFP4 checkpoint, under a hard Job Object memory cap.
$env:COMFYUI_MODELS = 'E:\ComfyUI-models'
$env:TELA_MODELS = 'E:\tela\models'
$env:TELA_PREVIEW_PROTO = 'ansi'
$capped = "E:\tela\test\capped_run.py"
python $capped $CapGB "E:\tela\test\$Name" -- E:\tela\bin\tela.exe render `
  --checkpoint E:\tela\models\diffusion_models\singularity-v2-dmad-nvfp4.safetensors --lora none `
  --text-encoder E:\tela\models\text_encoders\qwen3vl_32b_minimax_h3_int4.safetensors `
  --sampler er_sde --steps 6 --cfg 1.0 --spark on --vram-budget $Vram `
  --size $Size --frames $Frames --audio generate --seed 20261006 `
  --prompt "@E:\tela\test\lily_prompt.txt" -o "E:\tela\test\$Name.mp4"
