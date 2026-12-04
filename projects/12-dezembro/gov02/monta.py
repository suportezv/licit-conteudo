# O governo compra isso #2: carne para a merenda em Dourados/MS (PNCP 03155926000144-1-000159/2026, pregao SRP, ate 28/12).
import json,subprocess,os,math
from PIL import Image, ImageDraw, ImageFont
R='/home/user/licit-conteudo/'; F=R+'assets/fonts/Sora-Variable.ttf'; FPS=30; W,H=1080,1920
GRAF=(16,18,24); FLO=(36,61,50); LIM=(168,242,122); BR=(255,255,255); AP=(89,97,110); SUP=(244,246,249); AL=(196,92,38); CEL=(30,33,42)
X=['ffmpeg','-nostdin','-v','error','-y']; os.makedirs('tmp',exist_ok=True)
_f={}
def font(s,w=500):
    if (s,w) not in _f:
        f=ImageFont.truetype(F,s)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _f[(s,w)]=f
    return _f[(s,w)]
cl=lambda x:min(max(x,0),1); ease=lambda x:1-(1-cl(x))**3
def back(x,s=1.7): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
def nivela(src,dst):
    subprocess.run(X+['-i',src,'-ar','48000','-ac','1','tmp/x.wav'],timeout=60)
    m=subprocess.run(['ffmpeg','-nostdin','-i','tmp/x.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True,timeout=60).stderr
    mean=float(m.split('mean_volume:')[1].split('dB')[0])
    subprocess.run(X+['-i','tmp/x.wav','-af',f'volume={-21-mean:.2f}dB,alimiter=limit=0.8',dst],timeout=60)
SEG=['n1','n2','n3','n4']; GAP=0.12; S={}; words=[]; t=0.35
Wd=lambda k:json.load(open(f'audio/{k}.json'))
for k in SEG:
    nivela(f'audio/{k}.mp3',f'tmp/{k}.wav'); S[k]=t
    for x in Wd(k): words.append((t+x['start'],t+x['end'],x['text']))
    t+=dur(f'tmp/{k}.wav')+GAP
def at(k,word,fim=False,occ=1):
    n=0
    for w in Wd(k):
        if w['text'].lower().strip('.,:?!').startswith(word):
            n+=1
            if n==occ: return S[k]+w['end' if fim else 'start']
    raise SystemExit(f'ancora {k} {word}')
T0=t; LEAD=0.6
nivela('audio/n5.mp3','tmp/n5.wav'); f5=Wd('n5'); tw=lambda p,fim=False:[x['end' if fim else 'start'] for x in f5 if x['text'].lower().startswith(p)][0]
for x in f5: words.append((T0+LEAD+x['start'],T0+LEAD+x['end'],x['text']))
T_CAMPO=LEAD-0.1; T_DIG=LEAD+tw('cnpj',True); T_PIL=LEAD+tw('teste')-0.05; T_URL=LEAD+f5[-1]['end']+0.25; DASS=T_URL+2.3
subprocess.run(['/usr/bin/python3','/home/user/licit-conteudo/projects/10-ads-dezembro/assinatura.py','tmp/ass.mp4']+[f'{v:.2f}' for v in (T_CAMPO,T_DIG,T_PIL,T_URL,DASS)],timeout=600)
FIM=T0+DASS
grade=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(grade)
for x in range(0,W,90): g.line((x,0,x,H),fill=(255,255,255,9))
for y in range(0,H,90): g.line((0,y,W,y),fill=(255,255,255,9))
def fundo(c=GRAF):
    im=Image.new('RGB',(W,H),c); im.paste(grade,(0,0),grade); return im
def pill(d,cx,cy,t,f,fg=GRAF,bg=LIM,pad=(44,22)):
    w=d.textlength(t,font=f); h=f.size
    d.rounded_rectangle((cx-w/2-pad[0],cy-h/2-pad[1],cx+w/2+pad[0],cy+h/2+pad[1]),(h+2*pad[1])//2,fill=bg); d.text((cx,cy),t,font=f,fill=fg,anchor='mm')

# ---------- ancoras
tAco=at('n1','assougue'); tMer=at('n1','merenda'); tPre=at('n1','prefeitura'); tB=S['n2']; tDou=at('n2','dourados'); tVal=at('n2','9'); tCar=at('n2','carne'); tProp=at('n2','proposta')
tC=S['n3']-0.1; tRes=at('n3','reservada'); tMic=at('n3','microempresa'); tCad=at('n3','cada'); tGra=at('n3','grande'); tNao=at('n3','não')
tD=S['n4']-0.1; tCn=at('n4','você'); tCnF=at('n4','cnpj',True); tVe=min(at('n4','vê'),tCnF+0.55)
PNCP=Image.open('telas/m_pncp.png').convert('RGB')
CARNE=(178,58,52); ARROZ=(246,242,230); FEIJ=(110,62,40); VERD=(96,170,90)
def bandeja(d,cx,cy,t):
    k=back((t-0.15)/0.45,1.2)
    if k<=0: return
    w=int(760*k); h=int(470*k); x0=cx-w//2; y0=cy-h//2
    d.rounded_rectangle((x0,y0,x0+w,y0+h),40,fill=(206,212,220)); 
    if k<0.95: return
    C=[(x0+30,y0+30,x0+430,y0+440),(x0+450,y0+30,x0+730,y0+225),(x0+450,y0+245,x0+730,y0+440)]
    for c in C: d.rounded_rectangle(c,26,fill=(232,236,241))
    if t>=tAco+0.1:                                    # a carne cai na cavidade grande
        kk=cl((t-tAco-0.1)/0.35); yy=-500+(y0+235+500)*kk**2 if kk<1 else y0+235-18*abs(math.sin((t-tAco-0.45)*10))*max(0,1-(t-tAco-0.45)/0.5)
        d.ellipse((x0+90,yy-110,x0+370,yy+110),fill=CARNE); d.ellipse((x0+150,yy-60,x0+250,yy+20),fill=(214,110,100)); d.ellipse((x0+300,yy-30,x0+340,yy+10),fill=(250,240,230))
    if t>=tMer:
        k1=ease((t-tMer)/0.4); k2=ease((t-tMer-0.25)/0.4)
        c=C[1]; r=int(80*k1); mx=(c[0]+c[2])//2; my=(c[1]+c[3])//2; d.ellipse((mx-r*1.5,my-r,mx+r*1.5,my+r),fill=ARROZ)
        c=C[2]; r=int(80*k2); mx=(c[0]+c[2])//2; my=(c[1]+c[3])//2; d.ellipse((mx-r*1.5,my-r,mx+r*1.5,my+r),fill=FEIJ)
def cenaA(t):
    im=fundo(FLO); d=ImageDraw.Draw(im)
    k=back((t-0.1)/0.4); pill(d,W/2,260+30*(1-k),'O governo compra isso',font(46,600)) if t>0.1 else None
    if t>0.3: d.text((W/2,370),'#2 Alimentação',font=font(40),fill=(200,214,206),anchor='mm')
    bandeja(d,W/2,900,t)
    if t>=tPre:
        kk=back((t-tPre)/0.35,1.2); f=font(44,600); tx='Merenda escolar'; wv=d.textlength(tx,font=f)
        d.rounded_rectangle((W/2-wv/2-40,1240+40*(1-kk),W/2+wv/2+40,1330+40*(1-kk)),45,fill=SUP); d.text((W/2,1285+40*(1-kk)),tx,font=f,fill=FLO,anchor='mm')
    return im
def cenaB(t):
    im=fundo(); d=ImageDraw.Draw(im); k=ease((t-tB)/0.5)
    w=960; sc=w/PNCP.width; pg=PNCP.resize((w,int(PNCP.height*sc)),Image.LANCZOS)
    y=290+500*(1-k); d.rounded_rectangle((52,y-8,W-52,y+pg.height+8),20,fill=(60,64,74)); im.paste(pg,(60,int(y))); d=ImageDraw.Draw(im)
    pill(d,W/2,190,'Aberta no PNCP',font(46,600))
    CH=[(tDou,'Dourados/MS',None),(tVal,None,'valor'),(tCar,'Carne bovina, frango e peixe',None),(tProp,'Proposta até 28/12',None)]
    yy=y+pg.height+50
    for i,(tt,txt,tp) in enumerate(CH):
        if t<tt-0.1: continue
        kk=back((t-tt+0.1)/0.35,1.2); yc=yy+i*115+40*(1-kk)
        if tp=='valor':
            v=int(9472788*ease((t-tt)/0.8)); s='R$ '+f'{v:,}'.replace(',','.')
            d.rounded_rectangle((90,yc,W-90,yc+98),24,fill=LIM); d.text((130,yc+49),s,font=font(56,600),fill=GRAF,anchor='lm')
        else:
            d.rounded_rectangle((90,yc,W-90,yc+98),24,fill=SUP); d.text((130,yc+49),txt,font=font(44,600),fill=GRAF,anchor='lm')
    return im
ITENS=['Miolo de paleta','Carne moída','Isca de patinho','Filé de frango','Coxa e sobrecoxa','Filé de tilápia']
def cenaC(t):
    im=fundo(); d=ImageDraw.Draw(im)
    pill(d,W/2,190,'Itens do edital',font(46,600))
    kr=ease((t-tRes)/0.4)
    d.text((110,330),'Ampla disputa',font=font(34,600),fill=(150,158,170))
    if t>=tRes-0.1: d.text((W-110,330),'Cota ME/EPP',font=font(34,600),fill=LIM,anchor='ra')
    for i,n in enumerate(ITENS):
        tt=tC+0.12*i; kk=back((t-tt)/0.35,1.2)
        if t<tt: continue
        yy=400+i*112+30*(1-kk)
        d.rounded_rectangle((90,yy,660,yy+92),20,fill=SUP); d.text((124,yy+46),n,font=font(38,600),fill=GRAF,anchor='lm')
        hl=ease((t-tCad-0.15*i)/0.3) if t>=tCad else 0
        cor=tuple(int(a+(b-a)*kr) for a,b in zip((60,64,74),LIM)); 
        d.rounded_rectangle((690,yy,W-90,yy+92),20,fill=cor,outline=BR if hl>0.5 else None,width=5 if hl>0.5 else 0)
        if kr>0.5: d.text(((690+W-90)/2,yy+46),'ME/EPP' if t>=tMic+0.1*i else 'cota',font=font(36,600),fill=GRAF,anchor='mm')
    if t>=tGra-0.2:
        kg=ease((t-tGra+0.2)/0.45); bx=int(-460+(140+460)*kg)
        if t>=tNao: bx-=int(60*math.sin(min((t-tNao)/0.25,1)*math.pi))
        d.rounded_rectangle((bx,1250,bx+460,1450),26,fill=(70,76,90)); d.text((bx+230,1350),'Empresa grande',font=font(44,600),fill=BR,anchor='mm')
        d.line((690,1230,690,1470),fill=LIM,width=12)
        if t>=tNao:
            kn=back((t-tNao)/0.3); r=int(62*kn); cx,cy=830,1350
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(196,92,38)); 
            if kn>0.6: d.line((cx-28,cy-28,cx+28,cy+28),fill=BR,width=12); d.line((cx-28,cy+28,cx+28,cy-28),fill=BR,width=12)
    return im
CNPJ='12.345.678/0001-90'
LST=[('Prefeitura de Dourados/MS','Carne para a merenda','R$ 9.472.788','até 28/12'),('Prefeitura de Palhoça/SC','Gêneros da alimentação escolar','R$ 7.330.784','até 18/12'),('Colégio estadual, Pequizeiro/TO','Alimentação escolar','R$ 114.461','até 23/12')]
tEx=10**6; tDoc=10**6; tPg=10**6
def cenaD(t):
    im=fundo(); d=ImageDraw.Draw(im); pill(d,W/2,190,'profissiolicit.ai',font(44,600))
    if t<tEx:
        d.rounded_rectangle((60,290,W-60,1500),40,fill=SUP)
        d.text((110,350),'Licitações para sua empresa.',font=font(50,600),fill=GRAF); d.text((110,428),'Digite o CNPJ',font=font(32),fill=AP)
        d.rounded_rectangle((110,480,W-110,580),20,outline=FLO,width=4,fill=BR)
        n=int(len(CNPJ)*cl((t-tCn)/max(tCnF-tCn,0.4))); d.text((144,504),CNPJ[:n]+('|' if n<len(CNPJ) and int(t*4)%2 else ''),font=font(42),fill=GRAF)
        pr=cl((t-tCnF)/0.15)-cl((t-tCnF-0.15)/0.2); d.rounded_rectangle((110+6*pr,610+4*pr,W-110-6*pr,710-4*pr),20,fill=FLO); d.text((W/2,660),'Descobrir oportunidades grátis',font=font(36,600),fill=BR,anchor='mm')
        y=760
        for i,(a,b,c,e) in enumerate(LST):
            k=back((t-tVe-0.3*i)/0.35,1.2)
            if t>=tVe+0.3*i:
                yy=y+50*(1-k); d.rounded_rectangle((110,yy,W-110,yy+205),20,fill=BR,outline=(220,224,230),width=2)
                d.text((144,yy+24),a,font=font(28),fill=AP); d.text((144,yy+66),b,font=font(40,600),fill=GRAF); d.text((144,yy+132),f'{c}  ·  {e}',font=font(32),fill=FLO); d.text((W-144,yy+24),'PNCP',font=font(24,600),fill=(150,158,170),anchor='ra')
            y+=225
    else:
        k=back((t-tEx)/0.4,1.2); y=420+70*(1-k)
        d.rounded_rectangle((90,y,W-90,y+330),32,fill=SUP); d.text((140,y+44),'Exigência do edital',font=font(34),fill=AP)
        d.text((140,y+100),'Atestado de',font=font(58,600),fill=FLO); d.text((140,y+172),'capacidade técnica',font=font(58,600),fill=FLO)
        f=font(34,600); tx='Edital, p. 14'; wv=d.textlength(tx,font=f); kp=back((t-tPg)/0.3)
        if t>=tPg: d.rounded_rectangle((140,y+254+8*(1-kp),140+wv+48,y+312+8*(1-kp)),29,fill=LIM); d.text((164,y+263+8*(1-kp)),tx,font=f,fill=GRAF)
        if tPg<=t<tDoc+0.35:
            kk=back((t-tPg-0.1)/0.4,1.2)-ease((t-tDoc)/0.35); py=820+90*(1-kk)+(900*ease((t-tDoc)/0.35))
            pagina(d,170,py,W-170,py+640,640,ease((t-tPg-0.35)/0.35))
        DOCS=[('Certidão federal','válida até 14/03/2027','Em dia',False),('Certidão do FGTS','vence em 3 dias','Vence antes da entrega',True)]
        for i,(a,b,c,al) in enumerate(DOCS):
            tt=tDoc+0.35*i
            if t<tt: continue
            k=back((t-tt)/0.4,1.2); yy=820+300*i+70*(1-k)
            d.rounded_rectangle((90,yy,W-90,yy+260),32,fill=SUP,outline=AL if al else None,width=6 if al else 0)
            d.text((140,yy+36),a,font=font(56,600),fill=FLO); d.text((140,yy+120),b,font=font(36),fill=AP)
            f=font(32,600); wv=d.textlength(c,font=f); d.rounded_rectangle((140,yy+182,140+wv+44,yy+234),26,fill=AL if al else (220,236,226)); d.text((162,yy+190),c,font=f,fill=BR if al else FLO)
    return im

CEN=[(0,cenaA),(tB,cenaB),(tC,cenaC),(tD,cenaD)]
p=subprocess.Popen(X+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','tmp/corpo.mp4'],stdin=subprocess.PIPE)
N=round(T0*FPS)
for n in range(N):
    t=n/FPS; i=max(j for j,(a,_) in enumerate(CEN) if t>=a); a,fn=CEN[i]; im=fn(t)
    if i>0 and t-a<0.4:                                # quem entra sobe por cima; quem sai recua e escurece
        k=ease((t-a)/0.4); ant=CEN[i-1][1](t)
        s=1-0.06*k; an=ant.resize((int(W*s),int(H*s)),Image.BILINEAR); base=Image.new('RGB',(W,H),(0,0,0)); base.paste(an,((W-an.width)//2,(H-an.height)//2))
        base=Image.blend(base,Image.new('RGB',(W,H),(0,0,0)),0.55*k); base.paste(im,(0,int(H*(1-k))))
        ImageDraw.Draw(base,'RGBA').rectangle((0,int(H*(1-k))-40,W,int(H*(1-k))),fill=(0,0,0,70)); im=base
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
open('tmp/l.txt','w').write("file 'corpo.mp4'\nfile 'ass.mp4'\n")
subprocess.run(X+['-f','concat','-safe','0','-i','tmp/l.txt','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','tmp/v.mp4'],timeout=600)
def ts(x): h=int(x//3600); m=int(x%3600//60); return f"{h}:{m:02d}:{x%60:05.2f}"
sub=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Sora,64,&H00FFFFFF,&H00FFFFFF,&H00181210,&H80000000,1,0,0,0,100,100,-1,0,1,6,2,2,60,60,110,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
FIX={'Assougue':'Açougue','Proficio':'Profissio','Licite,':'Licit,','Licite':'Licit','9':'9','400':'400','28':'28'}
blk=[]
def flush():
    global blk
    if not blk: return
    sub.append(f"Dialogue: 0,{ts(blk[0][0])},{ts(blk[-1][1]-0.02)},L,,0,0,0,,{' '.join(w for _,_,w in blk)}\n"); blk=[]
for a,b,w in words:
    w=FIX.get(w,w)
    if blk and (a-blk[-1][1]>0.35 or len(blk)>=4 or sum(len(x[2]) for x in blk)+len(w)>22 or blk[-1][2][-1] in '.?!:'): flush()
    blk.append((a,b,w))
flush(); open('tmp/l.ass','w').write(''.join(sub))
Sx=R+'remotion/public/sfx/'; CARIMBO='/home/user/licit-conteudo/projects/10-ads-dezembro/storyboard-r2/audio/carimbo.wav'; TR=R+'remotion/public/trilha-tech-warm-33s.mp3'
ev=[('swell',0.1,0.3),('pop',0.25,0.4),(CARIMBO,tAco+0.45,0.45),('pop',tMer,0.4),('pop',tMer+0.25,0.4),('tique',tPre,0.45),('sweep',tB,0.3),('tique',tDou,0.45),('ping',tVal+0.8,0.4),('tique',tCar,0.45),('pop',tProp,0.45),('sweep',tC,0.3)]+[('tique',tC+0.12*i,0.35) for i in range(6)]+[('shimmer',tRes,0.35),('move',tGra-0.2,0.35),(CARIMBO,tNao,0.5),('sweep',tD,0.3),('typing',tCn,0.25)]+[('tique',tVe+0.3*i,0.45) for i in range(3)]+[('swell',T0+0.05,0.35),('typing',T0+T_CAMPO+0.2,0.3),('pop',T0+T_PIL,0.5),('shimmer',T0+T_URL,0.35)]
CAM=lambda nm:nm if nm.startswith('/') else Sx+nm+'.mp3'
ev=[e for e in ev if os.path.exists(CAM(e[0]))]
cmd=X[:]; fc=[]; mix=[]
for i,k in enumerate(SEG+['n5']):
    cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{i}]adelay={int((S[k] if k in S else T0+LEAD)*1000)}:all=1[a{i}]"); mix.append(f'[a{i}]')
n=len(SEG)+1
for j,(nm,tt,vol) in enumerate(ev):
    cmd+=['-i',CAM(nm)]; fc.append(f"[{n+j}]volume={vol},adelay={int(max(tt,0)*1000)}:all=1[e{j}]"); mix.append(f'[e{j}]')
cmd+=['-stream_loop','-1','-i',TR]; mi=n+len(ev)
fc.append(f"[{mi}]volume=0.10,atrim=0:{FIM},afade=t=in:d=1.0,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},loudnorm=I=-14.6:TP=-1.5:LRA=11,alimiter=limit=0.84[o]")
subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','tmp/a.wav'],timeout=300)
OUT='Licit_GovCompra02_Merenda.mp4'
subprocess.run(X+['-i','tmp/v.mp4','-i','tmp/a.wav','-vf',f"ass=tmp/l.ass:fontsdir={R}assets/fonts",'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],timeout=900)
print('dur',dur(OUT),round(T0,2))
