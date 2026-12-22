#!/usr/bin/env python3
"""Refaz SO o audio da peca renderizada: voz nova, kit de efeitos da Licit e trilha, a -14 LUFS. A imagem nao muda.
uso: remixa.py ../out/pd7_bruto.mp4 ../out/final.mp4"""
import re,subprocess,sys
sys.path.insert(0,'../../../assets/sfx/licit'); import kit
h=open('index.html').read(); A=[dict(re.findall(r'(?:data-)?([a-z-]+)="([^"]*)"',t)) for t in re.findall(r'<audio[^>]*>',h)]
voz=[a for a in A if re.fullmatch(r'n\d\d',a['id'])]; bed=[a for a in A if a['id'].startswith('bed')]; fx=[]; q=0
for a in A:
    if not a['id'].startswith('sfx'): continue
    o=a['src'].split('/')[-1][:-4]; t=float(a['start']); v=float(a['volume']); n=kit.ANT[o]
    if o=='whoosh' and v<.6: continue              # corte secundario fica sem som
    if o=='register': n=('nota','nota_mi','nota_sol')[q%3]; q+=1
    fx.append((n,t+(.15 if n=='ar' else 0),1))
fx=[f for f in fx if f[1]<133.4]+[('ar',133.8,1),('fecho',133.95,1),('nota_sol',134.3,.8)]  # fecho.py
ev=kit.eventos(fx,.45); print(len(fx),'->',len(ev),'efeitos')
c=['ffmpeg','-nostdin','-v','error','-y','-i',sys.argv[1]]; f=[]; m=[]; i=1
def add(p,t,v,extra=''):
    global i
    c.extend(['-i',p]); f.append(f"[{i}]aresample=48000,volume={v}{extra},adelay={int(t*1000)}:all=1[x{i}]"); m.append(f'[x{i}]'); i+=1
for a in voz: add(a['src'],float(a['start']),1)
for a in bed: d=float(a['duration']); add(a['src'],float(a['start']),.085,f",atrim=0:{d},afade=t=in:d=0.6,afade=t=out:st={d-.6}:d=0.6")
for p,t,v in ev: add(p,t,round(v*1.15,3))
D=float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',sys.argv[1]]))
f.append(''.join(m)+f"amix=inputs={len(m)}:normalize=0:duration=longest,atrim=0:{D},loudnorm=I=-13.8:TP=-1.5:LRA=11,volume=1.6dB,alimiter=limit=0.8:level=0[o]")
subprocess.run(c+['-filter_complex',';'.join(f),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',sys.argv[2]],check=True)
