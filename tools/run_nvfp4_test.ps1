# Quick tela smoke test (Lily, 5 s at 864x480) with the paths from kids-tales\config.json.
#   powershell -File tools\run_nvfp4_test.ps1 [-Name lily_test] [-Frames 121] [-Size 864x480] [-CapGB 25] [-Vram 12gb]
param([string]$Name = 'lily_test', [int]$Frames = 121, [string]$Size = '864x480', [double]$CapGB = 25, [string]$Vram = '12gb')
$here = $PSScriptRoot
$p = (& python -c "import sys,json; sys.path.insert(0, r'$here\..\engine'); import paths; print(json.dumps({'exe': paths.TELA_EXE, 'ckpt': paths.TELA_CKPT, 'te': paths.TELA_TE, 'models': paths.TELA_MODELS, 'vae': paths.H3_VAE_ROOT, 'capped': paths.CAPPED}))") | ConvertFrom-Json
$out = Join-Path $here 'test_out'
New-Item -ItemType Directory -Force $out | Out-Null
$env:COMFYUI_MODELS = $p.vae
$env:TELA_MODELS = $p.models
python $p.capped $CapGB "$out\$Name" -- $p.exe render `
  --checkpoint $p.ckpt --lora none --text-encoder $p.te `
  --sampler er_sde --steps 6 --cfg 1.0 --spark on --vram-budget $Vram `
  --size $Size --frames $Frames --seed 42 --audio generate `
  --prompt "@$here\lily_prompt.txt" -o "$out\$Name.mp4"
Write-Output "output: $out\$Name.mp4 (log: $out\$Name.log)"
