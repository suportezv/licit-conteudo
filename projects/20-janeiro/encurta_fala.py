"""Encurta pausas internas (>0,45 s vira 0,3 s) de fala sobre tela em omni/<k>_norma.mp3 + .json. uso: encurta_fala.py k ..."""
import sys,json,os,shutil,subprocess
os.makedirs('omni/orig',exist_ok=True)
for k in sys.argv[1:]:
    for s in (f'{k}_norma.mp3',f'{k}.json'):
        if not os.path.exists('omni/orig/'+s): shutil.copy('omni/'+s,'omni/orig/'+s)
    w=json.load(open(f'omni/orig/{k}.json')); c=[]
    for a,b in zip(w,w[1:]):
        g=b['start']-a['end']
        if g>.45: m=(a['end']+b['start'])/2; c.append((m-(g-.3)/2,m+(g-.3)/2))
    if not c: print(k,'ok'); continue
    keep=[];x=0
    for a,b in c: keep.append((x,a)); x=b
    sel='+'.join(f'between(t,{a:.3f},{b:.3f})' for a,b in keep)+f'+gte(t,{x:.3f})'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'omni/orig/{k}_norma.mp3','-af',f"aselect='{sel}',asetpts=N/SR/TB",f'omni/{k}_norma.mp3'],check=True)
    sh=lambda t:round(t-sum(min(max(t-a,0),b-a) for a,b in c),3)
    for y in w: y['start']=sh(y['start']); y['end']=sh(y['end'])
    json.dump(w,open(f'omni/{k}.json','w'),ensure_ascii=False); print(k,[(round(a,2),round(b,2)) for a,b in c])
