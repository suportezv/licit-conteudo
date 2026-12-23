SEQ={i:SQ[s[1]] for i,s in enumerate(SH)}
if len(sys.argv)>1:
    for x in sys.argv[1:]: quadro(float(x)).save(f'tmp/q_{float(x):05.1f}.jpg')
    print({k:round(v,1) for k,v in S.items()},round(T0,1)); sys.exit()
# render em quatro partes paralelas
N=round(T0*FPS); LEAD=.45; f5=P.w('n15'); nivela('audio/n15.mp3','tmp/n15.wav'); tw=lambda p,fim=False:[x['end' if fim else 'start'] for x in f5 if x['text'].lower().startswith(p)][0]
A=(LEAD-.1,LEAD+tw('cnpj',True),LEAD+tw('grátis')-.05,LEAD+f5[-1]['end']+.25); DA=A[3]+2.1; FIM=T0+DA
ass=subprocess.Popen(['/usr/bin/python3',R+'projects/15-ads-pack02/assinatura2.py','tmp/ass.mp4']+[f'{v:.2f}' for v in A+(DA,)])
pids=[]; NP=4
for p_ in ([int(x) for x in os.environ['PARTES'].split(',') if x] if 'PARTES' in os.environ else range(NP)):
    pid=os.fork()
    if pid==0:
        a,b=N*p_//NP,N*(p_+1)//NP; w=subprocess.Popen(X+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',f'tmp/p{p_}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b): w.stdin.write(quadro(n/FPS).tobytes())
        w.stdin.close(); w.wait(); os._exit(0)
    pids.append(pid)
for x in pids: assert os.waitpid(x,0)[1]==0
ass.wait(); open('tmp/l.txt','w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(NP))+"file 'ass.mp4'\n")
sub=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Sora,80,&H00FFFFFF,&H00FFFFFF,&H00181210,&H80000000,1,0,0,0,100,100,-1,0,1,7,2,2,50,50,300,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]; blk=[]
def flush():
    if blk: sub.append(f"Dialogue: 0,{ts(blk[0][0])},{ts(blk[-1][1]-.02)},L,,0,0,0,,{' '.join(('{\\c&H7AF2A8&}'+w+'{\\c&HFFFFFF&}') if any(c.isdigit() for c in w) else w for _,_,w in blk)}\n"); blk.clear()
for a,b,w in P.words+[(T0+LEAD+x['start'],T0+LEAD+x['end'],x['text']) for x in f5]:
    w=FIX.get(w,w)
    if blk and (a-blk[-1][1]>.35 or len(blk)>=3 or sum(len(x[2]) for x in blk)+len(w)>17 or blk[-1][2][-1] in '.?!:,'): flush()
    blk.append((a,b,w))
flush(); open('tmp/l.ass','w').write(''.join(sub))
sys.path.insert(0,R+'assets/sfx/licit'); import kit
ev=kit.eventos(EVS()+[('fecho',T0+.1,1),('teclas',T0+A[0]+.2,.9),('nota_sol',T0+A[2],.9)])
FO=[]
cmd=X[:]; fc=[]; mix=[]; n=0
for k in P.seg+['n15']: cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{n}]adelay={int((S[k] if k in S else T0+LEAD)*1000)}:all=1[x{n}]"); mix.append(f'[x{n}]'); n+=1
for nm,tt,v in ev: cmd+=['-i',nm]; fc.append(f"[{n}]volume={v},adelay={int(max(tt,0)*1000)}:all=1[x{n}]"); mix.append(f'[x{n}]'); n+=1
for i,s in FO:
    if s[1]=='h1' and s[2]==0 or 'audio' not in subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',f'omni/{s[1]}.mp4'],capture_output=True,text=True).stdout: continue
    du=SH[i+1][0]-s[0]; cmd+=['-i',f'omni/{s[1]}.mp4']; fc.append(f"[{n}:a]atrim={s[2]}:{s[2]+du},asetpts=PTS-STARTPTS,aresample=48000,volume=0.35,afade=t=in:d=0.05,afade=t=out:st={max(du-.25,0):.2f}:d=0.25,adelay={int(s[0]*1000)}:all=1[x{n}]"); mix.append(f'[x{n}]'); n+=1
cmd+=['-stream_loop','-1','-i',R+'remotion/public/trilha-tech-warm-33s.mp3']; fc.append(f"[{n}]volume=0.13,atrim=0:{FIM},afade=t=in:d=0.6,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},alimiter=limit=0.8:level=0[o]")
subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','-ac','2','tmp/a.wav'],timeout=300,check=True)
subprocess.run(X+['-f','concat','-safe','0','-i','tmp/l.txt','-i','tmp/a.wav','-vf',f"ass=tmp/l.ass:fontsdir={R}assets/fonts",'-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],timeout=900,check=True)
sys.path.insert(0,R+'projects/20-janeiro'); import nivel; nivel.nivel(OUT); print('dur',dur(OUT),round(T0,2))
