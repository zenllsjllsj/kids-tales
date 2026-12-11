#!/bin/bash
# Golden Goose probes (2,4,20,32,40,43), queued behind vertical-drama's ep01 batch (it had the GPU queue first)
# and then gag-shorts' queued 480p parts (max 25 min unless its tela runs). Then 5 quiet min, then tela_render
# (strict gate: no ComfyUI, >= 26.4 GB commit free before every attempt).
SP="C:/Users/CYNOS/AppData/Local/Temp/claude/s/509635351990/scratchpad"
T="/f/EA Gold/kids-tales/stories/golden-goose/tela"
mkdir -p "$T"
L="$T/probe_t768.log"
cnt() { powershell -NoProfile -ExecutionPolicy Bypass -File "$SP/count_py.ps1" "$1" | tr -d '\r\n '; }
tela_n() { powershell -NoProfile -Command "@(Get-Process tela -ErrorAction SilentlyContinue).Count" | tr -d '\r\n '; }
echo "$(date '+%F %T') queued probes 2,4,20,32,40,43 behind vertical-drama ep01 batch, then gag-shorts" > "$L"
while [ "$(cnt 'tela_render.py ep01')" != "0" ] || [ "$(cnt after_jack.py)" != "0" ]; do sleep 60; done
echo "$(date '+%F %T') vertical-drama batch over" >> "$L"
t0=$(date +%s); saw=0
while true; do
  if [ "$(tela_n)" != "0" ]; then saw=1; sleep 30; continue; fi
  if [ "$(cnt gag_tela.py)" = "0" ]; then echo "$(date '+%T') gag_tela done or gone" >> "$L"; break; fi
  if [ $saw = 0 ] && [ $(( $(date +%s) - t0 )) -gt 1500 ]; then echo "$(date '+%T') gag_tela still waiting, going ahead" >> "$L"; break; fi
  sleep 30
done
quiet=0
while [ $quiet -lt 10 ]; do
  sleep 30
  if [ "$(tela_n)" = "0" ] && [ "$(cnt tela_render)" = "0" ] && [ "$(cnt gpu_prep.py)" = "0" ] && [ "$(cnt nugget_ref.py)" = "0" ] && [ "$(cnt heroes.py)" = "0" ] && [ "$(cnt boards.py)" = "0" ] && [ "$(cnt audio_gen.py)" = "0" ] && [ "$(cnt 'ComfyUI*main.py')" = "0" ]; then
    quiet=$((quiet + 1))
  else
    quiet=0
  fi
done
echo "$(date '+%F %T') GPU quiet 5 min, starting probes" >> "$L"
cd "/f/EA Gold/kids-tales/engine" || exit 1
python -u tela_render.py golden-goose 2,4,20,32,40,43 --tag t768 --size 1344x768 --cap 25 --no-quotes --vram 12gb \
  --wait-max 43200 --need-gb 26.4 --attempts 3 >> "$L" 2>&1
echo "PROBE_EXIT $? $(date '+%F %T')" >> "$L"
