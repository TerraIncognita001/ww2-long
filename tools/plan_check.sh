#!/bin/bash
# The picture plan's hard checks before the 30 min of voicing: bash tools/plan_check.sh <story> [<story> ...]
# Each story runs in its own copy of the code (links to the caches), so a render that is running is not disturbed.
cd "$(dirname "$0")/.." || exit 1
root=$(pwd -W 2>/dev/null || pwd); bad=0; pids=()
one() {
  local t="${TMP:-/tmp}/ww2plan_$1"; t=$(cygpath -m "$t"); mkdir -p "$t/work"
  powershell.exe -NoProfile -Command "foreach(\$d in 'docs','fonts','lib','map','music','period','pics','sfx','sources','stories','tools','voice','work/photos','work/films'){ if(-not (Test-Path ('$t/'+\$d))){ New-Item -ItemType Junction -Path ('$t/'+\$d) -Target ('$root/'+\$d) | Out-Null } }" 
  cp ./*.py pronounce.json used.json stats.json "$t/"
  (cd "$t" && DRY_RUN=1 PYTHONIOENCODING=utf-8 PYTHONUTF8=1 "$root/.venv/Scripts/python" tools/plan_check.py "stories/long/$1.json" 2>&1 | grep -vE "^\s*$|Warning" | tail -4 | cut -c1-600; exit "${PIPESTATUS[0]}")
}
for x in "$@"; do one "$x" & pids+=($!); done
for p in "${pids[@]}"; do wait "$p" || bad=1; done
exit $bad
