# Kids Tales — นิทานการ์ตูน 3D ภาษาอังกฤษ ทำด้วย AI บนเครื่องเดียว

นิทานสาธารณะ (Grimm, อีสป, นิทานอังกฤษ) เล่าใหม่ด้วยตัวละครที่ออกแบบเอง เป็นวิดีโอ 3D การ์ตูนภาษาอังกฤษ
มีซับไฮไลต์ทีละคำสำหรับเด็กฝึกอ่าน ทุกขั้นตอนรันบนเครื่องตัวเอง ไม่มีค่าเครดิตรายคลิป

- วิดีโอ: **MiniMax-H3** ผ่านโปรแกรม **tela** (ตั้งแต่ 2026-12-08 แทน LongMai/ComfyUI Stage 1+2)
- บอร์ดตัวละคร: Qwen-Image 2.1 Turbo (ComfyUI)
- เสียงพากย์: edge-tts + ffmpeg rubberband (ผู้บรรยาย en-GB-Sonia ทุกตอน)
- เสียงบรรยากาศ: Stable Audio Open 1.0 / เพลง: ACE-Step v1 3.5B
- ตัดต่อ: ffmpeg + ซับ ASS ไฮไลต์ทีละคำ, 1080p, −14 LUFS

แผนและสถานะละเอียด: [PLAN.md](PLAN.md) · ข้อความโพสต์ทุกเรื่อง: [POSTS.md](POSTS.md)

## ตอนที่มี

| ตอน | เรื่อง | ความยาว | ฉาก | สถานะ |
|---|---|---|---|---|
| 1 | The Frog Prince | 2:00 | 14 | เสร็จ (อยู่ในโฟลเดอร์แยก `F:\EA Gold\frog-prince`, ไม่อยู่ใน repo นี้) |
| 2 | The Tortoise and the Hare | 2:00 | 14 | เสร็จ (LongMai) |
| 3 | The Lion and the Mouse | 2:00 | 14 | เสร็จ (tela) |
| 4 | The Three Little Pigs | 7:20 | 54 | เสร็จ (tela) |
| 5 | The Little Red Hen | 6:48 | 50 | เสร็จ (tela) |
| 6 | The Elves and the Shoemaker | 6:48 | 50 | เสร็จ (tela) |
| 7 | The Ugly Duckling | 6:48 | 50 | เสร็จ (tela) |
| 8 | Goldilocks and the Three Bears | 6:48 | 50 | เสร็จ (tela) |
| 9 | Stone Soup | 6:48 | 50 | เสร็จ (tela) |
| 10 | The Emperor's New Clothes | 6:48 | 50 | เสร็จ (tela) |
| 11 | Jack and the Beanstalk | 6:48 | 50 | เสร็จ (tela) 2026-12-11 |
| 12 | The Golden Goose | 6:48 | 50 | กำลังทำ: บท เสียง บอร์ด เพลงเสร็จแล้ว รอคิว GPU |

ตอน 3–11 รอเจ้าของตรวจก่อนโพสต์ (ยังไม่ได้อัปโหลดที่ไหน)

## โครงสร้าง

```
engine/                  โค้ดกลางที่ทุกเรื่องใช้ร่วมกัน
  kt.py                  โหลด story.py, path, ComfyUI client, ผู้บรรยาย, รีสตาร์ต ComfyUI
  voices.py              เสียงพากย์ทุกบรรทัด + เวลาแต่ละคำ (words.json)
  check.py               เช็กว่าทุกฉากพอดี 8 วินาที, ทุกบรรทัดถูกใช้, prompt สร้างได้
  boards.py              บอร์ดตัวละคร 3 แบบต่อตัว + แผ่นเลือก (choices.jpg) + pick
  audio_gen.py           เสียงบรรยากาศ (Stable Audio) + เพลงหลายท่อน (ACE-Step)
  tela_render.py         เรนเดอร์ทีละฉากด้วย tela ใต้เพดานหน่วยความจำ + ประตูรอ RAM/ComfyUI
  render.py              เส้นทางเก่า LongMai ComfyUI (Stage 1/2) ใช้กับตอน 2
  qc_grid.py             แผ่น QC 4 เฟรมต่อฉาก
  assemble.py            ตัดต่อทั้งเรื่อง: การ์ดชื่อเรื่อง, ฉาก, เสียง, เพลง duck, ซับไฮไลต์, THE END
  post_meta.py           หัวข้อ/คำอธิบาย/tags YouTube → stories/<slug>/out/youtube.txt + POSTS.md
stories/<slug>/
  story.py               สเปคเรื่อง: LINES (บท), BOARDS/DESC (ตัวละคร), LOC, PARTS (prompt ทีละฉาก),
                         VOICES, SFX, MUSIC, MUSIC_AT, POST
  storyboard.md          สตอรี่บอร์ดอ่านง่าย  ·  outline.md  โครงเรื่อง
  boards/cast.jpg        นักแสดงที่เลือกแล้ว (รูปเต็มอยู่ในเครื่องเท่านั้น)
  tela/reroll_list.txt   บันทึก QC: ฉากไหนแก้อะไร ใช้เทคไหน
  out/youtube.txt, subs.srt
tools/
  capped_run.py          Job Object memory cap + watchdog ฆ่า tela ถ้า commit ว่าง < 5 GB
                         (ตัวที่ใช้งานจริงอยู่ที่ E:\tela\test\capped_run.py)
  run_nvfp4_test.ps1, lily_prompt.txt   ชุดทดสอบ tela
  count_py.ps1, stop_comfy.ps1          ตัวช่วยเช็ก/หยุด process
  examples/*.sh          ตัวอย่างสคริปต์คิวงาน (รอคิว GPU, prep, probe, re-roll) ของ Jack และ Golden Goose
```

## ขั้นตอนทำหนึ่งเรื่อง (50 ฉาก × 8 วิ ≈ 6:48)

```bash
cd engine
python voices.py <slug>                    # เสียงพากย์ (~5 นาที)
python check.py <slug>                     # ต้องได้ OK
python boards.py <slug>                    # ต้องรัน ComfyUI ก่อน (kt.restart_comfy) ~33 วิ/รูป
python boards.py <slug> pick tom=1 ...     # เลือกนักแสดงจาก boards/choices.jpg
python audio_gen.py <slug>                 # เสียงบรรยากาศ + เพลง (ComfyUI)
# ปิด ComfyUI ก่อนเรนเดอร์ tela เสมอ
python tela_render.py <slug> 2,4,20 --tag t768 --size 1344x768 --cap 25 --no-quotes \
       --vram 12gb --need-gb 26.4 --wait-max 43200          # probe ฉากเสี่ยงก่อน แล้วค่อยทั้งเรื่อง
python qc_grid.py <slug> 1-8 --tag t768                     # ตรวจภาพ
SOURCE=tela TELA_TAG=t768 python assemble.py <slug>         # → stories/<slug>/out/<OUT_NAME>_tela.mp4
python post_meta.py --all                                   # ข้อความโพสต์
```

เทคที่ทำใหม่: `pNN_t768.mp4` เดิม → `pNN_t768a.mp4`, เทคที่เลือก copy เป็น `pNN_t768.mp4` แล้วจดใน `reroll_list.txt`

| ขั้น | เวลาโดยประมาณ |
|---|---|
| เขียนบท 50 ฉาก | 30–60 นาที |
| เสียงพากย์ + check | ~5 นาที |
| บอร์ดตัวละคร (12 ตัว × 3) | ~25 นาที + เปิด ComfyUI 5–6 นาที |
| เสียงบรรยากาศ + เพลง | ~10 นาที |
| probe 6–8 ฉาก | 25–35 นาที |
| เรนเดอร์ที่เหลือ | 225–270 วิ/ฉาก ≈ 3–3.5 ชม. |
| QC + ทำใหม่ 3–10 ฉาก | 15–45 นาที |
| ตัดต่อ + share copy + ข้อความโพสต์ | ~15 นาที |
| **รวม (GPU ว่าง)** | **~5–6 ชม. ต่อเรื่อง** |

## ติดตั้งบนเครื่องอื่น
ดูขั้นตอนใน [INSTALL.md](INSTALL.md) ซึ่งใช้ `setup\install.ps1` ติดตั้ง และ `python setup\setup.py doctor` ตรวจเครื่อง
- path ทั้งหมดอ่านจาก `config.json` ผ่าน `engine/paths.py` ไฟล์ `config.json` ไม่เข้า git ส่วนตัวอย่างอยู่ที่ `config.example.json`
- รายชื่อโมเดล ขนาด และ SHA256 อยู่ใน `setup/models.json`
- โค้ดที่เคยยืมจากโปรเจกต์อื่นย้ายเข้ามาใน repo แล้ว:
  - `engine/comfy.py` และ `engine/stills.py` (เดิมอยู่ใน kids-story)
  - `tools/capped_run.py`
  - `tools/comfy_start.ps1`
  - `engine/comfy_templates/` (เทมเพลต LongMai ของตอนที่ 2)

## แดชบอร์ด Tela Kids (หน้าจอดู/ตรวจ/สั่งงาน)

```powershell
.\telakids.ps1 start      # http://localhost:3600  (-DryRun = งานเรนเดอร์เป็นของปลอม ไม่ใช้ GPU)
.\telakids.ps1 status | open | stop | restart
```

- โค้ดอยู่ใน `dashboard/` ใช้ Python มาตรฐานล้วน ไม่ต้องลงอะไรเพิ่ม และเปิดให้เข้าได้จากเครื่องนี้เท่านั้น (127.0.0.1)
- **คลังเรื่อง**: ทุกเรื่องพร้อมขั้นตอน บท → เสียง → นักแสดง → เพลง → เรนเดอร์ → ตรวจ → ตัดต่อ → โพสต์
- **ไทม์ไลน์**: ทุกฉากแยกตามองก์, เล่น/เทียบ A-B เทค, ผ่าน/ต้องแก้, ใช้เทคนี้, แก้ shot text/seed, ทำเทคใหม่, เรนเดอร์ฉากที่ขาด, QC grid, ตัดต่อ
- ข้อมูลที่เขียนลงเรื่อง: `review.json` (ผลตรวจ คำขอแก้ และ seed ของเทคใหม่), `overrides.json` (shot text/seed ที่แก้จากหน้าจอ โดย `kt.load` จะรวมเข้า PARTS ให้เอง), บรรทัดใหม่ใน `tela/reroll_list.txt` เมื่อกด "ใช้เทคนี้"
- งานที่ใช้ GPU ทุกงานเรียกผ่าน `tela_render.py` (ใช้ cap, ประตู commit และการรอ ComfyUI แบบเดิม) ทำทีละงาน และจะเริ่มก็ต่อเมื่อ GPU ว่างครบ `quiet_s` วินาที คือไม่มี tela, ComfyUI หรือสคริปต์ GPU ของโปรเจกต์ใดรันอยู่ ปุ่มหยุดจะฆ่าเฉพาะ PID ที่แดชบอร์ดเริ่มเอง
- คิวและ log: `dashboard/state/jobs.json`, `stories/<slug>/tela/dash_<id>.log`

## สเปค tela บนเครื่องนี้

- RTX 5060 Ti 16 GB · RAM 31.4 GB (commit limit 58.4 GB) · โมเดลอยู่บน E: (NVMe)
- tela v0.5.8 (sfumato-ai, C++/CUDA, ต้องใช้การ์ด NVIDIA) ที่ `E:\tela`
- DiT: Singularity v2 + DMAD 4-step LoRA → NVFP4 (`singularity-v2-dmad-nvfp4.safetensors`, 12.8 GB)
- Text encoder: `qwen3vl_32b_minimax_h3_int4.safetensors` (14.7 GB, mmap stream ไม่กิน commit)
- ต่อฉาก: 1344×768, 24 fps, 8 วิ, มีเสียง; บังคับเสียงพากย์ของเรา ปากขยับตาม; ใช้บอร์ดตัวละครเป็นภาพอ้างอิง
- หน่วยความจำต่อฉาก: peak ~21 GB commit (DiT host copy 10.8 GB + arena 3.9 GB + heap); GPU ~12 GB

## กฎความปลอดภัยของเครื่อง (สำคัญ)

- เครื่องนี้รัน MT5 จริง 5 ตัว: **tela ต้องรันใต้ `capped_run.py` เสมอ** (`--cap 25`) watchdog ฆ่า tela ถ้า commit ว่าง < 5 GB
- `tela_render.py` จะไม่เริ่ม tela จนกว่า **ไม่มี ComfyUI** และ **commit ว่าง ≥ 26.4 GB** (`--need-gb`) ก่อนทุกฉาก; ถ้ารอเกิน `--wait-max` จะข้ามฉากนั้น ไม่ฝืนเริ่ม
- ComfyUI กับ tela ห้ามรันพร้อมกัน; GPU ใช้ร่วมกับโปรเจกต์ vertical-drama และ gag-shorts ทีละงาน
- หยุดสคริปต์คิวงานแล้ว ต้องเช็ก `tela.exe` / `capped_run.py` ที่ค้างด้วย

## บทเรียนการเขียน prompt สำหรับ tela

- อย่าใส่คำพูดใน prompt (`--no-quotes`) ไม่งั้นโมเดลแปะซับเองบนจอ; เสียงพากย์ที่บังคับยังทำให้ปากตรง
- กลุ่มตัวละคร: บอกจำนวนแน่นอน + ตำแหน่ง "ซ้ายไปขวา" + มุมด้านข้าง ป้องกันตัวละครแฝด
- ตัวละครที่ "เจอ/เห็น" ต้องอยู่ในเฟรมตั้งแต่เฟรมแรก ไม่งั้นมีหัวคนแปลก ๆ โผล่ขอบจอ
- ห้ามมีป้าย/ร้านที่มีป้าย: โมเดลเขียนตัวหนังสือมั่ว
- ระบุชื่อสีและอุปกรณ์ทุกชิ้น ไม่งั้นชุด/ของเปลี่ยนกลางเรื่อง
- ฉากว่าง (ไม่มีตัวละคร) ต้องมี retention "no characters" ไม่งั้นมีคนโผล่มา
- รายละเอียดเต็ม ๆ ดู docstring ต้น `stories/*/story.py`

## ไม่อยู่ใน repo

- วิดีโอ รูป เสียง เพลง (ราว 17 GB) อยู่ในเครื่องเท่านั้น ดู `.gitignore`
- โมเดล AI (tela, H3, Qwen-Image, Stable Audio, ACE-Step) และตัว tela ที่ `E:\tela`
- `boards.py` ใช้ `comfy.py` / `stills.py` จากโปรเจกต์ `F:\EA Gold\kids-story\engine`
- ตอน 1 The Frog Prince อยู่ที่ `F:\EA Gold\frog-prince`
