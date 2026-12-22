"""Montagem comum das pecas com personagem de janeiro. Chamar de dentro da pasta da peca.
monta(SEG, out, eventos): SEG = lista de dicts {k: fala, v: clipe em omni/ (ou None), off: 'fala'|segundo, tela: funcao(im,t,at)|None, zoom:(z,cx,cy)}; t = tempo dentro do plano.
A assinatura (fecho 'f') entra sozinha no fim. eventos(at,s,T0) devolve os sons do kit."""
import json,subprocess,os,sys,shutil
from PIL import Image,ImageDraw,ImageFont
R='/home/user/licit-conteudo/'; W,H,FPS=1080,1920,30; X=['ffmpeg','-nostdin','-v','error','-y']
GRAF=(16,18,24); FLO=(36,61,50); LIM=(168,242,122); BR=(255,255,255); AP=(89,97,110); SUP=(244,246,249); AL=(196,92,38)
sys.path.insert(0,R+'assets/sfx/licit'); import kit
_f={}
def font(s,w=500):
    if (s,w) not in _f: f=ImageFont.truetype(R+'assets/fonts/Sora-Variable.ttf',s); f.set_variation_by_axes([w]); _f[(s,w)]=f
    return _f[(s,w)]
cl=lambda x:min(max(x,0),1); ease=lambda x:1-(1-cl(x))**3
def back(x,s=1.3): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def fundo():
    im=Image.new('RGB',(W,H),GRAF); d=ImageDraw.Draw(im)
    for x in range(0,W,90): d.line((x,0,x,H),fill=(25,28,35))
    for y in range(0,H,90): d.line((0,y,W,y),fill=(25,28,35))
    return im
def cenario(q,z=1.25):
    """fundo de tela: o proprio cenario da cena, desfocado e escurecido, com aproximacao lenta. devolve f(t0,t)"""
    from PIL import ImageFilter
    a=Image.open(q).convert('RGB'); k=H*z/a.height; a=a.resize((round(a.width*k),round(H*z)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(16)); a=Image.blend(a,Image.new('RGB',a.size,GRAF),.5)
    def f(t0,t):
        e=1-.02*min(max(t-t0,0),7); w,h=W*z*.98*e,H*z*.98*e; x,y=(a.width-w)/2,(a.height-h)/2; return a.resize((W,H),Image.BILINEAR,(x,y,x+w,y+h))
    return f
def cresce(t,*ps):
    """altura que cresce a cada (instante, altura)"""
    h=ps[0][1]
    for ta,b in ps[1:]: h+=(b-h)*ease((t-ta)/.28)
    return h
def pill(d,cx,cy,t,f,fg=GRAF,bg=LIM):
    w=d.textlength(t,font=f); h=f.size; d.rounded_rectangle((cx-w/2-44,cy-h/2-22,cx+w/2+44,cy+h/2+22),(h+44)//2,fill=bg); d.text((cx,cy),t,font=f,fill=fg,anchor='mm')
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
def Wd(k): return json.load(open(f'omni/{k}.json'))
def nivela(src,dst,a,d):
    subprocess.run(X+['-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',src,'-ar','48000','-ac','1','tmp/x.wav'],timeout=60)
    m=subprocess.run(['ffmpeg','-nostdin','-i','tmp/x.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True,timeout=60).stderr
    subprocess.run(X+['-i','tmp/x.wav','-af',f"volume={-21-float(m.split('mean_volume:')[1].split('dB')[0]):.2f}dB,alimiter=limit=0.8:level=0,afade=t=in:d=0.03",dst],timeout=60)
def limpo(x): return x.lower().strip('.,:?!')
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
def monta(SEG,out,eventos,FIX={},DEST=(),trilha=0.10,ritmo=1.0):
    t=0.0; A={}; words=[]
    for i,s in enumerate(SEG):
        k=s['k']; w=Wd(k); a=max(w[0]['start']-s.get('pre',0.12),0); b=w[-1]['end']+s.get('pos',0.18)
        # corta pausa interna > 0,45 s so em fala sobre tela; em clipe, a pausa e atuacao
        if s.get('v') and s.get('off')is None: b=min(b,dur(f"omni/{s['v']}.mp4"))
        nivela(f'omni/{k}_norma.mp3',f'tmp/{k}.wav',a,b-a); A[k]=(t,a,b-a,w)
        for x in w: words.append((t+x['start']-a,t+x['end']-a,x['text']))
        t+=b-a
    def at(k,p,fim=False):
        for x in A[k][3]:
            if limpo(x['text']).startswith(p): return A[k][0]+x['end' if fim else 'start']-A[k][1]
        raise SystemExit(f'ancora {k} {p}')
    T0=t; LEAD=0.35; F=Wd('f')
    if ritmo!=1: subprocess.run(X+['-i','omni/f_norma.mp3','-af',f'atempo={ritmo}','tmp/f_r.mp3']); F=[dict(x,start=x['start']/ritmo,end=x['end']/ritmo) for x in F]
    fs='tmp/f_r.mp3' if ritmo!=1 else 'omni/f_norma.mp3'; f0=max(F[0]['start']-0.05,0); nivela(fs,'tmp/f.wav',f0,dur(fs)-f0-0.02)
    F=[(x['text'],x['start']-f0,x['end']-f0) for x in F]; tw=lambda p,fim=False:[b if fim else a for x,a,b in F if x.lower().startswith(p)][0]
    for x,a,b in F: words.append((T0+LEAD+a,T0+LEAD+b,x))
    TC=LEAD-0.1; TD=LEAD+tw('cnpj',True); TP=LEAD+tw('grátis')-0.05; TU=LEAD+F[-1][2]+0.25; DA=TU+2.2; FIM=T0+DA
    subprocess.run(['/usr/bin/python3',R+'projects/15-ads-pack02/assinatura2.py','tmp/ass.mp4']+[f'{v:.2f}' for v in (TC,TD,TP,TU,DA)],timeout=600)
    clips=[]
    for i,s in enumerate(SEG):
        k=s['k']; ini=A[k][0]; fim=ini+A[k][2]; n=round(fim*FPS)-round(ini*FPS); o=f'tmp/c{i:02d}.mp4'; enc=['-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p']
        if s.get('v'):
            off=A[k][1] if s.get('off') is None else s['off']; z,cx,cy=s.get('zoom',(1,.5,.5))
            vf=f"fps={FPS},scale={round(W*z/2)*2}:{round(H*z/2)*2}:flags=lanczos,crop={W}:{H}:(iw-{W})*{cx}:(ih-{H})*{cy},unsharp=5:5:0.45,setsar=1,tpad=stop_mode=clone:stop_duration=3"
            subprocess.run(X+['-ss',f'{off:.3f}','-i',f"omni/{s['v']}.mp4",'-vf',vf,'-frames:v',str(n),'-an']+enc+['tmp/b.mp4'],timeout=600); shutil.move('tmp/b.mp4',o)
        if s.get('tela'):
            q=subprocess.Popen(X+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']+enc+['tmp/b.mp4'],stdin=subprocess.PIPE)
            r=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',o,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE) if s.get('v') else None
            for j in range(n):
                im=Image.frombytes('RGB',(W,H),r.stdout.read(W*H*3)) if r else fundo()
                q.stdin.write(s['tela'](im,ini+j/FPS,at).tobytes())
            q.stdin.close(); q.wait(); shutil.move('tmp/b.mp4',o)
        clips.append(o)
    open('tmp/l.txt','w').write(''.join(f"file '{os.path.basename(c)}'\n" for c in clips+['tmp/ass.mp4']))
    subprocess.run(X+['-f','concat','-safe','0','-i','tmp/l.txt','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-r',str(FPS),'tmp/v.mp4'],timeout=900)
    sub=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Sora,76,&H00FFFFFF,&H00FFFFFF,&H00181210,&H80000000,1,0,0,0,100,100,-1,0,1,6,2,2,60,60,290,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
    blk=[]
    def flush():
        if blk:
            tx=' '.join(('{\\c&H7AF2A8&}'+w+'{\\c&HFFFFFF&}') if limpo(w) in DEST else w for _,_,w in blk)
            sub.append(f"Dialogue: 0,{ts(blk[0][0])},{ts(blk[-1][1]-0.02)},L,,0,0,0,,{tx}\n"); blk.clear()
    lim=[A[s['k']][0] for s in SEG]+[T0]
    for a,b,w in words:
        w=FIX.get(w,w)
        if blk and (a-blk[-1][1]>0.35 or len(blk)>=3 or sum(len(x[2]) for x in blk)+len(w)>19 or blk[-1][2][-1] in '.?!:' or any(blk[-1][0]<l<=a+0.01 for l in lim)): flush()
        blk.append((a,b,w))
    flush(); open('tmp/l.ass','w').write(''.join(sub))
    ev=kit.eventos(eventos(at,lambda k:A[k][0],T0)+[('fecho',T0+0.1,1),('teclas',T0+TC+0.2,.9),('nota_sol',T0+TP,.9)])
    cmd=X[:]; fc=[]; mix=[]; ks=[(s['k'],A[s['k']][0]) for s in SEG]+[('f',T0+LEAD)]
    for i,(k,ini) in enumerate(ks): cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{i}]adelay={int(ini*1000)}:all=1[a{i}]"); mix.append(f'[a{i}]')
    m=len(ks)
    for j,(p,tt,v) in enumerate(ev): cmd+=['-i',p]; fc.append(f"[{m+j}]volume={v},adelay={int(tt*1000)}:all=1[e{j}]"); mix.append(f'[e{j}]')
    cmd+=['-stream_loop','-1','-i',R+'remotion/public/trilha-tech-warm-33s.mp3']; mi=m+len(ev)
    fc.append(f"[{mi}]volume={trilha},atrim=0:{FIM},afade=t=in:d=1.2,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
    fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},loudnorm=I=-14:TP=-1.5:LRA=11,volume=1dB,alimiter=limit=0.8:level=0[o]")
    subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','tmp/a.wav'],timeout=300)
    subprocess.run(X+['-i','tmp/v.mp4','-i','tmp/a.wav','-vf',f"ass=tmp/l.ass:fontsdir={R}assets/fonts",'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],timeout=900)
    import nivel; nivel.nivel(out)
    lu=subprocess.run(['ffmpeg','-nostdin','-i',out,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].split()
    print(out,round(dur(out),1),'s','LUFS',lu[lu.index('I:')+1],[(s['k'],round(A[s['k']][0],1)) for s in SEG],'fecho',round(T0,1))
