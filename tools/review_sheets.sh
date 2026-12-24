#!/bin/bash
# The sheets to LOOK at after a local render: bash tools/review_sheets.sh <story>  -> work/<story>/{sheet,intro,t}.jpg
cd "$(dirname "$0")/.." || exit 1; x=$1; O=work/$x/out; W=work/$x
P=$(.venv/Scripts/python -X utf8 -c "import json;print(' '.join(p['id'] for p in json.load(open('stories/long/$x.json',encoding='utf-8')).get('promos',[])))")
for p in $P; do [ -f $O/promo/$p.mp4 ] || cp work/promo/$p.mp4 $O/promo/; done
grep -E "exit" $W/local.log | tail -1; grep -E "length|period audio|refuse|promo teaser|EARS" $W/render.log | cut -c1-200
ffmpeg -v error -y -i $O/final.mp4 -vf "fps=1/5,scale=240:-1,tile=11x17" -frames:v 1 $W/sheet.jpg
ffmpeg -v error -y -t 48 -i $O/final.mp4 -vf "fps=1/2,scale=320:-1,tile=6x4" -frames:v 1 $W/intro.jpg
i=0; for p in $P; do i=$((i+1)); echo "$p $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/promo/$p.mp4)"; ffmpeg -v error -y -i $O/promo/$p.mp4 -vf "fps=1,scale=200:-1,tile=15x1" -frames:v 1 $W/t$i.jpg; done
ffmpeg -v error -y -i $W/t1.jpg -i $W/t2.jpg -filter_complex vstack $W/t.jpg
echo "flat frames (blank picture, >= 0.7 s):"
ffmpeg -v error -i $O/final.mp4 -vf fps=4,scale=64:36,format=gray -f rawvideo - | .venv/Scripts/python -c "
import sys,numpy as np
a=np.frombuffer(sys.stdin.buffer.read(),np.uint8).reshape(-1,36*64).astype(float); s=(np.percentile(a,95,axis=1)-np.percentile(a,5,axis=1))
r=0
for i,v in enumerate(list(s)+[99]):
    if v<14: r+=1
    else:
        if r>=3: print('  %d:%04.1f for %.1f s'%((i-r)//4//60,(i-r)/4%60,r/4))
        r=0"
.venv/Scripts/python -X utf8 -c "
import json;m=json.load(open('$O/metadata.json',encoding='utf-8'))['upload']['snippet'];print(m['title']);print(m['description'][:1100])"
