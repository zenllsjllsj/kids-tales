# ติดตั้ง kids-tales บนเครื่องใหม่

คู่มือนี้ใช้ติดตั้งเครื่องมือชุดเดียวกับเครื่องต้นแบบ ได้แก่ tela v0.5.8 และ MiniMax-H3 (DMAD, NVFP4), Qwen-Image 2.1 Turbo, Stable Audio Open, ACE-Step, edge-tts และ ffmpeg
ติดตั้งครบแล้วจะสร้างนิทานแบบเดียวกับตอนที่ 3–14 ได้

## สเปกขั้นต่ำ
| | ต้นแบบ | ขั้นต่ำ |
|---|---|---|
| OS | Windows 11 | Windows 10/11 64-bit |
| GPU | RTX 5060 Ti 16 GB (Blackwell) | NVIDIA 16 GB; การ์ดที่ไม่ใช่ RTX 50 จะได้ checkpoint แบบ INT4 ซึ่งเรายังไม่ได้ทดสอบ |
| RAM | 32 GB + page file (commit รวม 56 GB) | 32 GB; tela ต้องมี commit ว่าง ≥ 26.4 GB ต่อฉาก |
| ดิสก์ | NVMe | พื้นที่ว่าง ~100 GB บน NVMe: โมเดล ~71 GB, checkpoint ที่ quantize แล้ว ~13 GB และงานของแต่ละเรื่อง |
| อื่น ๆ | ฟอนต์ Comic Sans MS / Arial (มากับ Windows), อินเทอร์เน็ตสำหรับ edge-tts | |

## ขั้นตอน
1. **ติดตั้ง ComfyUI portable (NVIDIA)** เวอร์ชัน 0.37 ขึ้นไป (ต้นแบบใช้ 0.42) จาก github.com/comfyanonymous/ComfyUI/releases แล้วแตกไฟล์ไว้ เช่น `C:\AI\ComfyUI_windows_portable` ไม่ต้องลง custom node เพิ่ม
2. **Stable Audio Open เป็นโมเดลแบบ gated** (ข้ามได้ถ้าไม่ต้องการเสียงบรรยากาศ):
   1. ล็อกอิน huggingface.co แล้วกด accept ที่หน้า stabilityai/stable-audio-open-1.0
   2. สร้าง token แบบ read
   3. ตั้งค่า token ใน PowerShell:
   ```powershell
   $env:HF_TOKEN = "hf_..."
   ```
3. **รันตัวติดตั้ง** จากโฟลเดอร์ repo:
   ```powershell
   powershell -ExecutionPolicy Bypass -File setup\install.ps1 -ComfyRoot C:\AI\ComfyUI_windows_portable -TelaDir C:\AI\tela
   ```
   ตัวติดตั้งจะถามก่อนทุกขั้นที่ต้องดาวน์โหลด ถ้าไม่อยากให้ถามให้เติม `-Yes` และเติม `-Smoke` ถ้าต้องการเรนเดอร์คลิปทดสอบ 5 วิท้ายสุด
   สิ่งที่ตัวติดตั้งทำตามลำดับ (ขั้นไหนทำไว้แล้วจะข้าม จึงรันซ้ำได้ และถ้าดาวน์โหลดค้างกลางทาง รันใหม่จะโหลดต่อจากเดิม):
   1. ติดตั้ง Python 3.11 ผ่าน winget ถ้ายังไม่มี จากนั้นต้องเปิดหน้าต่างใหม่แล้วรันซ้ำ
   2. เขียน `config.json` เก็บ path ของเครื่องนี้
   3. `pip install -r requirements.txt` (edge-tts, Pillow)
   4. ติดตั้ง ffmpeg แบบ full build (winget `Gyan.FFmpeg`) ถ้ายังไม่มีหรือมีไม่ครบ filter rubberband/ass/drawtext/loudnorm
   5. ดาวน์โหลด tela v0.5.8 จาก GitHub แล้วตรวจ SHA256 กับ `SHA256SUMS.txt` ของ release
   6. ดาวน์โหลดโมเดล 11 ไฟล์จาก Hugging Face (รายการ ขนาด และ SHA256 อยู่ใน `setup/models.json`)
   7. รัน `tela quantize` เพื่อรวม DMAD LoRA เข้ากับ Singularity v2 ได้ไฟล์ `singularity-v2-dmad-nvfp4.safetensors` (ใช้ ~1 นาที) หลังจากนั้นลบไฟล์ต้นทางใน `<tela>\models\source` (~21 GB) ทิ้งได้
   8. รัน `doctor` ตรวจทั้งหมด
4. **ตรวจเครื่องได้ทุกเมื่อ** (คำสั่งนี้ไม่แก้อะไรในเครื่อง):
   ```powershell
   python setup\setup.py doctor
   ```
   ถ้าต้องการตรวจ SHA256 ของโมเดลทุกไฟล์ด้วย ให้เติม `--verify` (ใช้เวลานาน)

## โฟลเดอร์หลังติดตั้ง
```
<tela_dir>\bin\tela.exe
<tela_dir>\models\diffusion_models\singularity-v2-dmad-nvfp4.safetensors   (สร้างจาก quantize)
<tela_dir>\models\text_encoders\qwen3vl_32b_minimax_h3_int4.safetensors
<tela_dir>\comfy-models\vae\minimax_h3_video_vae_int8_convrot.safetensors + minimax_h3_audio_vae_fp32.safetensors
<ComfyUI>\models\diffusion_models\qwen_image_2.1_turbo_int8_convrot.safetensors
<ComfyUI>\models\text_encoders\qwen3vl_8b_int8_convrot.safetensors, t5_base.safetensors
<ComfyUI>\models\vae\qwen_image_2.1_vae_bf16.safetensors
<ComfyUI>\models\checkpoints\stable-audio-open-1.0.safetensors, ace_step_v1_3.5b.safetensors
```
ถ้าโมเดลอยู่ที่อื่นอยู่แล้ว ไม่ต้องย้ายไฟล์ ให้แก้ path ใน `config.json` แทน (ดูคีย์ทั้งหมดได้ใน `config.example.json`):
`tela_models`, `tela_checkpoint`, `tela_text_encoder`, `h3_vae_root`, `comfy_root`

## ค่าหน่วยความจำ (config.json)
- `tela_cap_gb` 25: เพดาน RAM ของ tela ต่อหนึ่งฉาก บังคับผ่าน `tools/capped_run.py` (Job Object + watchdog)
- `tela_need_gb` 26.4: ก่อนเริ่มแต่ละฉาก tela_render จะรอจนมี commit ว่างถึงค่านี้
- `tela_vram` 12gb, `tela_size` 1344x768

ถ้าเครื่องมี RAM มากกว่าต้นแบบหรือไม่มีโปรแกรมอื่นเปิดค้าง ใช้ค่าเดิมได้เลย ถ้าเครื่องค้างที่ "รอ commit" ให้ปิดโปรแกรมอื่นหรือเพิ่มขนาด page file ไม่แนะนำให้ลดตัวเลขเหล่านี้

## ทำนิทานหลังติดตั้ง
ดูขั้นตอนใน README.md ตั้งแต่ voices → boards → audio_gen → tela_render → assemble หรือสั่งงานผ่านแดชบอร์ด:
```powershell
powershell -File telakids.ps1 start
```
แล้วเปิด http://localhost:3600

## เรื่องใหม่จากแดชบอร์ด (AI เขียนบท)
กดปุ่ม **+ เรื่องใหม่** ในคลังเรื่อง แล้วเลือกโครงเรื่องจาก OUTLINES.md หรือพิมพ์ชื่อนิทานเอง จากนั้นเลือก AI
`dashboard/ai_story.py` จะให้ AI เขียน `story.py` แล้วทำเสียงพากย์และรัน `check.py` ให้ ถ้าตรวจไม่ผ่านจะส่ง error กลับให้ AI แก้ สูงสุด 3 รอบ
AI ทำได้แค่ตอบเป็นโค้ด ไม่ได้รันคำสั่งหรือเขียนไฟล์เอง
ต่อจากนั้นใช้แท็บ **เตรียมเรื่อง** ทำตามลำดับ:
1. อนุมัติบท หรือพิมพ์สิ่งที่ต้องแก้แล้วส่งให้ AI แก้
2. ทำบอร์ดตัวละคร (คิว GPU) แล้วคลิกเลือกรูปที่ชอบ
3. ทำเสียงบรรยากาศและเพลง (คิว GPU)
4. เรนเดอร์

งานบอร์ดและเพลงจะเปิด ComfyUI ให้เองตอนเริ่ม และปิดให้เมื่อเสร็จ

เลือก AI ได้ที่ `config.json` คีย์ `ai_backend`:
| ค่า | ต้องเตรียม |
|---|---|
| `claude` (ค่าเริ่มต้น) | Claude Code ที่ล็อกอินแล้ว: ติดตั้ง Claude Code CLI แล้วรัน `claude` ครั้งหนึ่งพิมพ์ `/login` หรือตั้ง `ANTHROPIC_API_KEY` ตัว Claude Code ที่มากับแอป Claude Desktop ใช้แทนไม่ได้ เพราะแอปไม่แชร์การล็อกอินให้โปรแกรมอื่น ถ้าตัว CLI ไม่อยู่ใน PATH ให้ใส่ path ที่ `claude_exe` |
| `opencode` | OpenCode ที่ตั้ง provider ไว้แล้ว ถ้าต้องการเลือกโมเดลให้ใส่ที่ `opencode_model` เช่น `ollama/qwen3:14b` |
| `ollama` | Ollama พร้อมโมเดลที่ตั้งใน `ollama_model` (ค่าเริ่มต้น qwen3:14b) งานนี้ใช้ GPU จึงต้องเข้าคิวรอ tela |
| `openai` | เซิร์ฟเวอร์ที่รองรับ OpenAI API ตั้ง URL ที่ `openai_url` ชื่อโมเดลที่ `openai_model` และใส่ key ใน env ตามชื่อที่ตั้งไว้ใน `openai_key_env` |

## ปัญหาที่พบบ่อย
- **ครั้งแรกที่รัน tela.exe แล้ว Windows ขึ้นเตือน**: เกิดจาก Smart App Control หรือ antivirus เพราะไฟล์ไม่มีลายเซ็น ให้รันใหม่อีกครั้ง
- **ดาวน์โหลดจาก Hugging Face ค้าง**: ตัวติดตั้งใช้ curl ซึ่งโหลดต่อจากเดิมได้ ให้รันคำสั่งเดิมซ้ำ
- **ComfyUI ปิดเองตอนเริ่ม เพราะ log มีอีโมจิ**: ให้เปิดผ่าน `tools/comfy_start.ps1` เพราะสคริปต์นี้บังคับ UTF-8 ไว้แล้ว และ `kt.restart_comfy()` ก็เรียกสคริปต์นี้
- **อย่ารัน ComfyUI กับ tela พร้อมกัน**: tela_render จะรอจนกว่า ComfyUI จะปิด
