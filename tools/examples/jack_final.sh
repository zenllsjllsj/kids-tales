#!/bin/bash
# Jack and the Beanstalk final GPU run: still-missing parts (t768) + re-rolls (t768b), then REROLL_EXIT (shared marker).
# --vram 14gb (was 12gb) to lower host commit; 5 attempts per part.
cd "/f/EA Gold/kids-tales/engine" || exit 1
T=../stories/jack-beanstalk/tela
R=$T/reroll_t768b.log
OPTS="--size 1344x768 --cap 25 --no-quotes --vram ${VRAM:-14gb} --wait-max ${WAITMAX:-14400} --need-gb ${NEED:-25.5} --attempts 5"
missing() { m=""; for i in $(seq 1 50); do [ -f "$T/$(printf 'p%02d_t768.mp4' $i)" ] || m="$m,$i"; done; echo "${m#,}"; }
M=$(missing)
RR=$(grep -oE "[0-9]+" $T/reroll_parts.txt | paste -sd, -)
echo "$(date '+%F %T') final run, missing: ${M:-none}; reroll parts: $RR; opts: $OPTS" > "$R"
[ -n "$M" ] && python -u tela_render.py jack-beanstalk "$M" --tag t768 $OPTS >> "$R" 2>&1
[ -n "$RR" ] && python -u tela_render.py jack-beanstalk "$RR" --tag t768b $OPTS >> "$R" 2>&1
echo "REROLL_EXIT $? $(date '+%F %T')" >> "$R"
