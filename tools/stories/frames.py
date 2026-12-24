import json,subprocess,glob,sys
from PIL import Image,ImageDraw
st,out=sys.argv[1],sys.argv[2]
d=json.load(open(st,encoding='utf-8'));F=d['films']
def fr(k,t):
    src=glob.glob(f'work/films/{k}.*')[0];c=F[k].get('crop');vf=(f'crop={c},' if c else '')+'format=gray,scale=200:112'
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',src,'-frames:v','1','-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return Image.frombytes('RGB',(200,112),raw) if len(raw)==200*112*3 else Image.new('RGB',(200,112),'red')
cells=[]
L=[('pre',s) for s in d['pre']]
for ci,c in enumerate(d['chapters']):
    L+=[(f"{ci}.{s['s']}",s) for s in c['shots']]+[(f"{ci}b{b['after']}",s) for b in c.get('beats',[]) for s in b['shots']]
for p in d['promos']: L+=[('p',s) for s in p['shots']]
for n,s in L:
    if 'film' in s:
        for t in (s['from']+.1,s['to']-.15):
            im=fr(s['film'],t);ImageDraw.Draw(im).text((3,2),f"{n} {s['film'][-5:]} {t:.1f}",fill='yellow',stroke_width=1,stroke_fill='black');cells.append(im)
W=10;sh=Image.new('RGB',(200*W,112*((len(cells)+W-1)//W)))
for i,c in enumerate(cells): sh.paste(c,(200*(i%W),112*(i//W)))
sh.save(out,quality=82);print(sh.size)
