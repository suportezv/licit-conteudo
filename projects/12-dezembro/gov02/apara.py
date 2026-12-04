# Encurta pausas internas da narracao (>0.45 s vira 0.3 s): audio/<k>.mp3 + audio/<k>.json; originais em audio/orig/.
import sys,json,os,shutil,subprocess
MAX=0.45; FICA=0.3; os.makedirs('audio/orig',exist_ok=True)
for k in sys.argv[1:]:
    for s in ('.mp3','.json'):
        if not os.path.exists(f'audio/orig/{k}{s}'): shutil.copy(f'audio/{k}{s}',f'audio/orig/{k}{s}')
    w=json.load(open(f'audio/orig/{k}.json')); c=[]
    for a,b in zip(w,w[1:]):
        g=b['start']-a['end']
        if g>MAX: m=(a['end']+b['start'])/2; c.append((m-(g-FICA)/2,m+(g-FICA)/2))
    if not c: print(k,'ok'); continue
    keep=[];x=0
    for c0,c1 in c: keep.append((x,c0)); x=c1
    sel='+'.join(f'between(t,{a:.3f},{b:.3f})' for a,b in keep)+f'+gte(t,{x:.3f})'
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'audio/orig/{k}.mp3','-af',f"aselect='{sel}',asetpts=N/SR/TB",f'audio/{k}.mp3'],check=True)
    sh=lambda t:t-sum(min(max(t-c0,0),c1-c0) for c0,c1 in c)
    for y in w: y['start']=round(sh(y['start']),3); y['end']=round(sh(y['end']),3)
    json.dump(w,open(f'audio/{k}.json','w'),ensure_ascii=False); print(k,[(round(a,2),round(b,2)) for a,b in c])
