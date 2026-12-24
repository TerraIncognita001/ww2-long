#!/bin/bash
# Local render with voice No. 3 (the voice pack for GitHub): bash tools/render_local.sh <who> <story> [<story> ...]
# <who> = the autopilot lock's name. Waits while Andrii plays (a game / a busy GPU), starts VoiceStudio when it is
# closed, renders one by one, keeps the lock fresh. Output: work/<story>/out/, log: work/<story>/render.log.
# A render that was cut off goes on from the voiced chapters (voice/ is the cache): just run it again.
cd "$(dirname "$0")/.." || exit 1
PY=.venv/Scripts/python; who=$1; shift
playing() { # a known game, or the GPU busy although no render of ours runs yet (5 looks, 2 s apart)
  tasklist | grep -qiE "NeedForSpeed|GTA5|cs2.exe|RDR2" && return 0
  local n=0; for i in 1 2 3 4 5; do u=$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | head -1); [ "${u:-0}" -gt 70 ] && n=$((n+1)); sleep 2; done
  [ $n -ge 4 ]
}
rendering() { # another longform.py is running: work/final.mp4 and VoiceStudio are shared, so never two at a time
  powershell.exe -NoProfile -Command "if (Get-CimInstance Win32_Process -Filter \"Name like 'python%'\" | Where-Object CommandLine -like '*longform.py*') { exit 0 } else { exit 1 }"
}
while true; do $PY tools/autopilot.py lock "$who" >/dev/null 2>&1; sleep 300; done & beat=$!
trap 'kill $beat 2>/dev/null' EXIT
bad=0
for x in "$@"; do
  mkdir -p "work/$x"; touch "work/$x/start.stamp"
  until ! rendering; do echo "$(date +%H:%M) another render runs: waiting"; sleep 60; done
  until ! playing; do echo "$(date +%H:%M) a game / busy GPU: waiting"; sleep 120; done
  if ! curl -s -m 5 localhost:3900/health >/dev/null; then
    echo "$(date +%H:%M) starting VoiceStudio"
    powershell.exe -NoProfile -Command "Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = '\"C:\\Users\\andri\\AppData\\Local\\Programs\\VoiceStudio\\VoiceStudio.exe\"' } | Out-Null"
  fi
  ok=; for i in $(seq 1 40); do $PY tools/vs_probe.py >/dev/null 2>&1 && ok=1 && break; sleep 30; done
  [ -n "$ok" ] || { echo "$(date +%H:%M) VoiceStudio does not speak: $x NOT rendered"; bad=1; continue; }
  echo "render $x start $(date +%H:%M)"
  DRY_RUN=1 L_WORKERS=2 L_PROMOS=1 L_STORY=stories/long/$x.json PYTHONIOENCODING=utf-8 $PY -u longform.py > "work/$x/render.log" 2>&1
  e=$?; echo "render $x exit $e $(date +%H:%M)"; [ $e = 0 ] || { bad=1; tail -5 "work/$x/render.log"; continue; }
  rm -rf "work/$x/out"; mkdir -p "work/$x/out/promo"; cp work/final.mp4 work/cover.png work/captions.srt work/metadata.json "work/$x/out/"
  cp work/promo/${x}_*.mp4 "work/$x/out/promo/" 2>/dev/null
  ffmpeg -v error -y -i "work/$x/out/final.mp4" -vf "fps=1/8,scale=320:-1,tile=8x12" -frames:v 1 "work/$x/sheet.jpg"
  grep -E "period audio failed|EARS|refuse|promo teaser|^ears" "work/$x/render.log" | cut -c1-220
done
exit $bad
