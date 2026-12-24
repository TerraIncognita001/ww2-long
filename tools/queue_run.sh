#!/bin/bash
# Queue ONE rendered + pushed story on YouTube: bash tools/queue_run.sh <story> <NY day YYYY-MM-DD> <16:00|21:00>
# (21:00 London = that day 16:00 NY; 02:00 London = the day BEFORE 21:00 NY). GitHub's concurrency group keeps only ONE
# waiting run: a second dispatch CANCELS it, so this waits until nothing waits, starts the run, follows it to the end.
R=TerraIncognita001/ww2-long; x=$1; day=$2; ny=$3
cd "$(dirname "$0")/.." || exit 1
[ -n "$ny" ] || { echo "usage: queue_run.sh <story> <NY day> <16:00|21:00>"; exit 1; }
waiting() { gh run list -R $R --workflow long.yml -L 10 --json status -q '[.[]|select(.status!="completed" and .status!="in_progress")]|length' 2>/dev/null; }
until [ "$(waiting)" = "0" ]; do sleep 30; done
id=$(gh workflow run long.yml -R $R -f dry_run=false -f story=stories/long/$x.json -f release_date=$day -f publish_ny=$ny | grep -oE '[0-9]+$')
echo "$(date +%H:%M) $x -> run $id, release $day $ny New York"
[ -n "$id" ] || exit 1
until [ "$(gh run view $id -R $R --json status -q .status 2>/dev/null)" = "completed" ]; do sleep 45; done
c=$(gh run view $id -R $R --json conclusion -q .conclusion); echo "$(date +%H:%M) $x: $c"
gh run view $id -R $R --log 2>/dev/null | grep -iE "uploaded|scheduled release|period audio failed|thumbnail|Traceback|exit code|refuse|length:" | cut -d$'\t' -f3- | cut -c1-240 | tail -15
[ "$c" = success ]
