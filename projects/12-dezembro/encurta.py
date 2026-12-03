# Encurta pausas longas dentro de um clipe (video do Omni + voz convertida + json de palavras), com corte seco.
# uso: encurta.py pasta clipe [clipe...]   (guarda os originais em omni/orig/)
import sys,json,os,shutil,subprocess
X=['ffmpeg','-nostdin','-v','error','-y']; MAX=0.45; FICA=0.3
d=sys.argv[1]; os.makedirs(f'{d}/omni/orig',exist_ok=True)
for k in sys.argv[2:]:
    o=f'{d}/omni/orig/'
    for suf in ('.mp4','_norma.mp3','.json'):
        if not os.path.exists(o+k+suf): shutil.copy(f'{d}/omni/{k}{suf}',o+k+suf)
    w=json.load(open(o+k+'.json'))
    cortes=[]
    for j in range(len(w)-1):
        g=w[j+1]['start']-w[j]['end']
        if g>MAX: m=(w[j]['end']+w[j+1]['start'])/2; cortes.append((m-(g-FICA)/2,m+(g-FICA)/2))
    if not cortes: print(k,'sem pausa longa'); continue
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o+k+'.mp4']))
    keep=[];a=0
    for c0,c1 in cortes: keep.append((a,c0)); a=c1
    keep.append((a,dur))
    sel='+'.join(f'between(t,{x:.3f},{y:.3f})' for x,y in keep)
    subprocess.run(X+['-i',o+k+'.mp4','-vf',f"select='{sel}',setpts=N/FRAME_RATE/TB",'-af',f"aselect='{sel}',asetpts=N/SR/TB",'-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',f'{d}/omni/{k}.mp4'],check=True)
    subprocess.run(X+['-i',o+k+'_norma.mp3','-af',f"aselect='{sel}',asetpts=N/SR/TB",f'{d}/omni/{k}_norma.mp3'],check=True)
    def sh(t): return t-sum(min(max(t-c0,0),c1-c0) for c0,c1 in cortes)
    for x in w: x['start']=round(sh(x['start']),3); x['end']=round(sh(x['end']),3)
    json.dump(w,open(f'{d}/omni/{k}.json','w'),ensure_ascii=False); print(k,'cortes',[(round(a,2),round(b,2)) for a,b in cortes])
