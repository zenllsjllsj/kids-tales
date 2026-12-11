#!/bin/bash
# Resume Jack's final run after vertical-drama gpu_prep.py: needs 5 quiet minutes in a row
# (no gpu_prep.py / boards.py / audio_gen.py / ComfyUI main.py python process), then jack_final.sh (12gb, need 26.4).
SP="C:/Users/CYNOS/AppData/Local/Temp/claude/s/509635351990/scratchpad"
R="/f/EA Gold/kids-tales/stories/jack-beanstalk/tela/reroll_t768b.log"
cnt() { powershell -NoProfile -ExecutionPolicy Bypass -File "$SP/count_py.ps1" "$1" | tr -d '\r\n '; }
echo "$(date '+%F %T') paused: GPU lent to gag-shorts nugget_ref.py (after vertical-drama gpu_prep.py); resumes after 5 quiet min" > "$R"
quiet=0
while [ $quiet -lt 10 ]; do
  sleep 30
  if [ "$(cnt gpu_prep.py)" = "0" ] && [ "$(cnt nugget_ref.py)" = "0" ] && [ "$(cnt heroes.py)" = "0" ] && [ "$(cnt boards.py)" = "0" ] && [ "$(cnt audio_gen.py)" = "0" ] && [ "$(cnt 'ComfyUI*main.py')" = "0" ]; then
    quiet=$((quiet + 1))
  else
    quiet=0
  fi
done
VRAM=12gb NEED=26.4 bash "$SP/jack_final.sh"
