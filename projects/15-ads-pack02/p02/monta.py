import json,subprocess,os
FPS=30; AT=1.12
X=['ffmpeg','-nostdin','-v','error','-y']
os.makedirs('tmp',exist_ok=True)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
def Wd(k): return json.load(open(f'omni/{k}.json'))
def nivela(src,dst,ss=None,t=None,af=''):
    cut=(['-ss',f'{ss:.3f}','-t',f'{t:.3f}'] if ss is not None else [])
    subprocess.run(X+cut+['-i',src]+(['-af',af] if af else [])+['-ar','48000','-ac','1','tmp/x.wav'],timeout=60)
    m=subprocess.run(['ffmpeg','-nostdin','-i','tmp/x.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True,timeout=60).stderr
    mean=float(m.split('mean_volume:')[1].split('dB')[0])
    subprocess.run(X+['-i','tmp/x.wav','-af',f'volume={-21-mean:.2f}dB,alimiter=limit=0.8,afade=t=in:d=0.03',dst],timeout=60)
SEG=['c1','c2','c3','c4']; TTS={'c3'}
PRE={'c1':0.25}; POS={'c1':0.12,'c2':0.15,'c3':0.2,'c4':0.35}
t=0.0; A={}; words=[]
for k in SEG:
    sc=AT if k in TTS else 1.0
    w=[dict(x,start=x['start']/sc,end=x['end']/sc) for x in Wd(k)]
    a=max(w[0]['start']-PRE.get(k,0.12),0); b=w[-1]['end']+POS.get(k,0.2)
    if k in TTS:
        subprocess.run(X+['-i',f'omni/{k}_norma.mp3','-af',f'atempo={AT}','tmp/at.wav'],timeout=60); nivela('tmp/at.wav',f'tmp/{k}.wav',a,b-a)
    else:
        b=min(b,dur(f'omni/{k}.mp4')); nivela(f'omni/{k}_norma.mp3',f'tmp/{k}.wav',a,b-a)
    A[k]=(t,a,b-a,w)
    for x in w: words.append((t+x['start']-a,t+x['end']-a,x['text']))
    t+=b-a
s=lambda k:A[k][0]
def at(k,p,fim=False):
    for x in A[k][3]:
        if x['text'].lower().strip('.,:?!').startswith(p): return s(k)+(x['end' if fim else 'start'])-A[k][1]
    raise SystemExit(f'ancora {k} {p}')
T0=t; LEAD=0.35
subprocess.run(X+['-i','omni/f_norma.mp3','-af',f'atempo={AT}','tmp/fa.wav'],timeout=60); nivela('tmp/fa.wav','tmp/f.wav')
F=[(x['text'],x['start']/AT,x['end']/AT) for x in Wd('f')]
tw=lambda p,fim=False:[b if fim else a for x,a,b in F if x.lower().startswith(p)][0]
A['f']=(T0+LEAD,0,0,[])
for x,a,b in F: words.append((T0+LEAD+a,T0+LEAD+b,x))
T_CAMPO=LEAD-0.1; T_DIG=LEAD+tw('cnpj',True); T_PIL=LEAD+tw('grátis')-0.05; T_URL=LEAD+F[-1][2]+0.25; DASS=T_URL+2.2
subprocess.run(['/usr/bin/python3','../assinatura2.py','tmp/ass.mp4']+[f'{v:.2f}' for v in (T_CAMPO,T_DIG,T_PIL,T_URL,DASS)],timeout=600)
FIM=T0+DASS
OVC=A['c2'][3][0]['start']
P=[('c','omni/c1',s('c1'),A['c1'][1],None,0),
   ('c','omni/c2',s('c2'),A['c2'][1],'campo',OVC-A['c2'][1]-0.1),
   ('g','t_l0',s('c3'),0,None,0),
   ('g','t_l1',at('c3','computador')-0.05,0,None,0),
   ('g','t_l2',at('c3','merenda')-0.05,0,None,0),
   ('g','t_l3',at('c3','ar-')-0.05,0,None,0),
   ('c','omni/c4',s('c4'),A['c4'][1],None,0),
   ('a','tmp/ass',T0,0,None,0)]
clips=[]
for i,(tp,src,ini,off,ov,ovt) in enumerate(P):
    fim=P[i+1][2] if i+1<len(P) else FIM
    n=round(fim*FPS)-round(ini*FPS); o=f'tmp/c{i:02d}.mp4'
    enc=['-frames:v',str(n),'-an','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',o]
    if tp=='g':
        subprocess.run(X+['-loop','1','-i',f'telas/{src}.png','-vf',f'fps={FPS},format=yuv420p']+enc,timeout=600)
    elif tp=='z':
        subprocess.run(X+['-loop','1','-i',f'telas/{src}.png','-vf',f"scale=2160:3840,zoompan=z='1+0.0009*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps={FPS},format=yuv420p"]+enc,timeout=600)
    else:
        base=f"[0:v]fps={FPS},scale=1080:1920:flags=lanczos"+(",unsharp=5:5:0.5" if tp=='c' else "")+",setsar=1,tpad=stop_mode=clone:stop_duration=3[v]"
        cmd=X+['-ss',f'{max(off,0):.3f}','-i',f'{src}.mp4']
        if ov:
            cmd+=['-loop','1','-i',f'ov/{ov}.png']; fc=base+f";[1:v]format=rgba,fade=t=in:st={ovt:.2f}:d=0.18:alpha=1[o];[v][o]overlay=0:0:enable='gte(t,{ovt:.2f})'[x]"
        else: fc=base+";[v]null[x]"
        subprocess.run(cmd+['-filter_complex',fc,'-map','[x]']+enc,timeout=600)
    clips.append(o)
open('tmp/l.txt','w').write(''.join(f"file '{os.path.basename(c)}'\n" for c in clips))
subprocess.run(X+['-f','concat','-safe','0','-i','tmp/l.txt','-c','copy','tmp/v.mp4'],timeout=300)
def ts(x): h=int(x//3600); m=int(x%3600//60); return f"{h}:{m:02d}:{x%60:05.2f}"
sub=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Sora,84,&H00FFFFFF,&H00FFFFFF,&H00181210,&H80000000,1,0,0,0,100,100,-1,0,1,7,2,2,60,60,330,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
DEST={'obra.'}
FIX={'300':'300'}
blk=[]
def flush():
    global blk
    if not blk: return
    a=blk[0][0]; b=blk[-1][1]-0.02
    txt=' '.join(('{\\c&H7AF2A8&}'+w+'{\\c&HFFFFFF&}') if w.lower() in DEST else w for _,_,w in blk)
    sub.append(f"Dialogue: 0,{ts(a)},{ts(b)},L,,0,0,0,,{txt}\n"); blk=[]
for a,b,w in words:

    w=FIX.get(w,w)
    if blk and (a-blk[-1][1]>0.35 or len(blk)>=3 or sum(len(x[2]) for x in blk)+len(w)>17 or blk[-1][2][-1] in '.?!:'): flush()
    blk.append((a,b,w))
flush(); open('tmp/l.ass','w').write(''.join(sub))
S='/home/user/licit-conteudo/remotion/public/sfx/'; TR='/home/user/licit-conteudo/remotion/public/trilha-tech-warm-33s.mp3'
ev=[('pop',s('c2')+OVC-A['c2'][1],0.4),('sweep',s('c3'),0.3),('pop',at('c3','computador')-0.05,0.4),('pop',at('c3','merenda')-0.05,0.4),('pop',at('c3','ar-')-0.05,0.4),('sweep',s('c4'),0.25),('swell',T0+0.05,0.35),('typing',T0+T_CAMPO+0.2,0.3),('pop',T0+T_PIL,0.5),('shimmer',T0+T_URL,0.35)]
ks=SEG+['f']; cmd=X[:]; fc=[]; mix=[]
for i,k in enumerate(ks):
    cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{i}]adelay={int(A[k][0]*1000)}:all=1[a{i}]"); mix.append(f'[a{i}]')
n=len(ks)
for j,(nm,tt,vol) in enumerate(ev):
    cmd+=['-i',S+nm+'.mp3']; fc.append(f"[{n+j}]volume={vol},adelay={int(tt*1000)}:all=1[e{j}]"); mix.append(f'[e{j}]')
cmd+=['-stream_loop','-1','-i',TR]; mi=n+len(ev)
fc.append(f"[{mi}]volume=0.09,atrim=0:{FIM},afade=t=in:d=1.5,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},loudnorm=I=-14.6:TP=-1.5:LRA=11,alimiter=limit=0.84[o]")
subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','tmp/a.wav'],timeout=300)
OUT='Licit_P2_02_Norma_NaoESoObra_v1.mp4'
subprocess.run(X+['-i','tmp/v.mp4','-i','tmp/a.wav','-vf',"ass=tmp/l.ass:fontsdir=/home/user/licit-conteudo/assets/fonts",'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],timeout=900)
print('dur',round(dur(OUT),2),'T0',round(T0,2),[(p[1].split('/')[-1],round(p[2],2)) for p in P])
