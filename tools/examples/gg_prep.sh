#!/bin/bash
# Golden Goose prep: character boards + sfx/music (ComfyUI). First give gag-shorts' queued 480p probe
# (gag_tela.py, waiting since 07:17) its turn: wait while its tela runs; if it has not started within 20 min, go.
SP="C:/Users/CYNOS/AppData/Local/Temp/claude/s/509635351990/scratchpad"
L="/f/EA Gold/kids-tales/stories/golden-goose/prep.log"
cnt() { powershell -NoProfile -ExecutionPolicy Bypass -File "$SP/count_py.ps1" "$1" | tr -d '\r\n '; }
tela_n() { powershell -NoProfile -Command "@(Get-Process tela -ErrorAction SilentlyContinue).Count" | tr -d '\r\n '; }
echo "$(date '+%F %T') waiting for gag-shorts' queued probe (max 20 min unless it starts)" > "$L"
t0=$(date +%s); saw=0
while true; do
  if [ "$(tela_n)" != "0" ]; then saw=1; sleep 30; continue; fi
  if [ "$(cnt gag_tela.py)" = "0" ]; then echo "$(date '+%T') gag_tela done or gone" >> "$L"; break; fi
  if [ $saw = 0 ] && [ $(( $(date +%s) - t0 )) -gt 1200 ]; then echo "$(date '+%T') gag_tela still waiting, going ahead" >> "$L"; break; fi
  sleep 30
done
cd "/f/EA Gold/kids-tales/engine" || exit 1
python -u -c "import kt; kt.restart_comfy()" >> "$L" 2>&1
python -u boards.py golden-goose >> "$L" 2>&1; echo "BOARDS_EXIT $?" >> "$L"
RESTART=1 python -u audio_gen.py golden-goose >> "$L" 2>&1; echo "AUDIO_EXIT $?" >> "$L"
powershell -NoProfile -ExecutionPolicy Bypass -File "$SP/stop_comfy.ps1" >> "$L" 2>&1
echo "PREP_EXIT $(date '+%F %T')" >> "$L"
