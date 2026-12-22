# Por Dentro #9: sem atestado. Todo em stop motion por poses (motor do #8), sem clipe de video.
import sys,os,glob; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'../../22-na-licit'); from base import *
from PIL import ImageFilter
OUT='../Licit_PorDentro09_SemAtestado_v1.mp4'; VM=(226,72,60)
P=Peca([f'n{i:02d}' for i in range(1,13)],gap=0.06); at=P.at; S=P.S; T0=P.T0+.35
# (inicio, clipe, trecho do clipe em s)  | tempo do clipe corre linear entre c0 e c1 ate o proximo plano
A_=lambda k,p,o=1,d=-.04: at(k,p,occ=o)+d
SH=[(0,'a1'),(A_('n01','e'),'a2'),(S['n02']-.03,'b1'),(S['n03']-.03,'c1'),(A_('n03','seu'),'c2'),(S['n04']-.03,'d1'),(A_('n04','a',2),'d2'),(A_('n04','documento',1,-.15),'d3'),
(S['n05']-.03,'e1'),(A_('n05','cliente'),'e2'),(S['n06']-.03,'f1'),(S['n07']-.03,'g1'),(A_('n07','você'),'g2'),(A_('n08','40'),'h1'),(A_('n08','35'),'h2'),(A_('n08','com'),'h3'),
(S['n09']-.03,'i1'),(S['n10']-.03,'j1'),(A_('n10','pede',1,-.15),'j2'),(A_('n11','porta',1,-.15),'k1'),(A_('n12','você',1,-.1),'l1')]
IMP=[]
# ---------- STOP MOTION: poses a 12 quadros por segundo, cenario travado, camera so com aproximacao lenta ----------
import cv2, numpy as np
SM=12
def _q(k,n): return f'q/{k}.png' if n==0 else f'p/{k}_{n}.png'
R_=lambda k,L:[(S[k]+t if isinstance(t,float) else at(k,t)-.05,n) for t,n in L]
SQ={'a1':[(0,0)]+R_('n01',[('governo',1),('prova',2),('fez',1),('antes',3)]),
'a2':[(0,0)]+R_('n01',[('sua',1),('vez',2)]),
'b1':[(0,0)]+R_('n02',[('atestado',1),('técnica',0),('cliente',1),('entregou',2)]),
'c1':[(0,1)]+R_('n03',[('mesmo',0)]),'c2':[(0,0)]+R_('n03',[('não',1),('serve',2)]),
'd1':[(0,0)]+R_('n04',[('cunhado',1),(2.1,2)]),
'd2':[(0,1)]+R_('n04',[('nota',0),('não',2)]),
'd3':[(0,1)]+R_('n04',[('deixar',2),('seis',0),('fora',3)]),
'e1':[(0,0)]+R_('n05',[('verdade',2),('lembra',0),('mesas',1),(5.0,2),('particular',0)]),
'e2':[(0,1)]+R_('n05',[('assina',0),('atestado',2)]),
'f1':[(0,3)]+R_('n06',[('que',4),('quantidade',0),('data',4),('deu',0),('nota',1),('guardada',2)]),
'g1':[(0,0)]+R_('n07',[('200',1),('lei',0),('prova',1),('metade',2)]),
'g2':[(0,0)]+R_('n07',[('30',2)])+R_('n08',[('você',0)]),
'h1':[(0,0)]+R_('n08',[('restaurante',1)]),'h2':[(0,0)]+R_('n08',[('escritório',1)]),
'h3':[(0,1)]+R_('n08',[('105',0),(7.4,2),('passou',0),(8.6,2),('só',3),('edital',4)]),
'i1':[(0,1)]+R_('n09',[('começa',0),(2.85,2),('compra',0),('entrega',2),('dispensar',3)]),
'j1':[(0,0)]+R_('n10',[('bancos',1),('prazo',2)]),
'j2':[(0,1)]+R_('n10',[('atestado',0),('hora',2)])+R_('n11',[('seu',0)]) ,
'k1':[(0,1)]+R_('n11',[('trancada',2),('abre',3)]),
'l1':[(0,0)]+R_('n12',[(2.4,1),(3.2,0),(4.0,1),(4.8,0),(5.6,1),(6.4,0)])}
def seqs(): return {i:SQ[s[1]] for i,s in enumerate(SH)}
_im={}; _mx={}; _fl={}
def pimg(k,n):
    if (k,n) not in _im: _im[k,n]=cv2.imread(_q(k,n))
    return _im[k,n]
GX,GY=np.meshgrid(np.arange(1024,dtype=np.float32),np.arange(1536,dtype=np.float32))
def masca(k):   # onde o boneco se mexe: uniao das diferencas entre poses
    if k not in _mx:
        b=pimg(k,0); m=np.zeros(b.shape[:2],np.uint8); n=1
        while os.path.exists(_q(k,n)): m|=((cv2.GaussianBlur(cv2.absdiff(b,pimg(k,n)),(0,0),6).max(2)>14)*255).astype(np.uint8); n+=1
        m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((45,45),np.uint8)),np.ones((25,25),np.uint8)); _mx[k]=cv2.GaussianBlur(m,(0,0),22).astype(np.float32)/255
    return _mx[k]
def meio(k,a,b,f):   # quadro intermediario por fluxo optico, dura 1/12 s
    if (k,a,b) not in _fl:
        A,B=[cv2.resize(cv2.cvtColor(pimg(k,n),6),(512,768)) for n in (a,b)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        _fl[k,a,b]=[cv2.resize(d.calc(x,y,None),(1024,1536))*2 for x,y in ((A,B),(B,A))]
    F,G=_fl[k,a,b]; mg=np.hypot(F[...,0],F[...,1])[masca(k)>.5]
    if k=='g3' or mg.size and np.percentile(mg,97)>26: return pimg(k,b)   # gesto grande: corte seco de pose
    wa=cv2.remap(pimg(k,a),GX-F[...,0]*f,GY-F[...,1]*f,1,borderMode=1); wb=cv2.remap(pimg(k,b),GX-G[...,0]*(1-f),GY-G[...,1]*(1-f),1,borderMode=1)
    return wb if f>=.5 else wa
def boneco(i,k,t):
    L=SEQ[i]; tq_=math.floor(t*SM+1e-6)/SM; j=max(x for x in range(len(L)) if x==0 or tq_>=L[x][0]-1e-6); n=L[j][1]; kk='f1' if k=='f1p' else k
    if j and tq_-L[j][0]<1/SM: im=meio(kk,L[j-1][1],n,.4)
    elif j and tq_-L[j][0]<2/SM: im=meio(kk,L[j-1][1],n,.75)
    else: im=pimg(kk,n)
    # respiro do boneco: muda a cada 1/6 s, no maximo 2,5 px; cenario parado
    if kk not in ('f1','k1'):
        p=math.floor(t*6); m=masca(kk); dx=1.3*math.sin(p*2.1); dy=2.4*math.sin(p*.9)
        im=cv2.remap(im,GX+m*dx,GY+m*dy,1,borderMode=1)
    return Image.fromarray(im[...,::-1])
# camera por plano: (zoom, centro x, centro y) inicio e fim. Sempre aproximacao curta e continua, sem panoramica
CAM={'a1':((1.02,.38,.6),(1.1,.36,.66)),'a2':((1.02,.5,.5),(1.09,.5,.46)),'b1':((1.0,.48,.5),(1.05,.5,.45)),'c1':((1.02,.45,.5),(1.07,.45,.46)),'c2':((1.03,.55,.45),(1.08,.55,.4)),
'd1':((1.02,.55,.5),(1.08,.55,.46)),'d2':((1.0,.5,.5),(1.05,.52,.42)),'d3':((1.0,.4,.6),(1.08,.38,.66)),'e1':((1.02,.45,.5),(1.09,.45,.46)),'e2':((1.02,.5,.5),(1.07,.52,.47)),
'f1':((1.2,.46,.4),(1.27,.46,.42)),'g1':((1.0,.42,.5),(1.04,.4,.6)),'g2':((1.0,.45,.5),(1.03,.45,.4)),'h1':((1.0,.52,.5),(1.05,.52,.45)),'h2':((1.0,.5,.5),(1.05,.45,.52)),'h3':((1.0,.5,.5),(1.03,.5,.4)),
'i1':((1.0,.5,.5),(1.06,.52,.55)),'j1':((1.0,.42,.5),(1.05,.4,.55)),'j2':((1.0,.5,.5),(1.06,.5,.48)),'k1':((1.0,.45,.5),(1.05,.45,.55)),'l1':((1.02,.5,.5),(1.05,.5,.5))}
SEQ=seqs(); IMP=[(at('n05','assina')-.05,5)]; PJ=[0,0,1]; FI=[i for i,s in enumerate(SH) if s[1]=='f1'][0]
def plano(t):
    i=max(j for j,s in enumerate(SH) if t>=s[0]); a,k=SH[i]; b=SH[i+1][0] if i+1<len(SH) else T0; u=(t-a)/(b-a)
    A=boneco(i,k,t); A=papel(A,t) if k=='f1' else A; c=CAM[k]; z,cx,cy=[p+(r-p)*u for p,r in zip(*c)]; w=864/z; h=1536/z; x=min(max(cx*1024-w/2,0),1024-w); y=min(max(cy*1536-h/2,0),1536-h); PJ[:]=[x,y,W/w]
    im=A.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))
    for ti,am in IMP:   # so dois impactos: madeira batendo na bancada e pilha caindo
        if 0<=t-ti<.3:
            e=am*(1-(t-ti)/.3)**2; dx=e*math.sin((t-ti)*70); dy=e*math.cos((t-ti)*60); g=1.012; w,h=W/g,H/g; im=im.resize((W,H),Image.BICUBIC,box=((W-w)/2+max(min(dx,5),-5),(H-h)/2+max(min(dy,9),-9),(W+w)/2+max(min(dx,5),-5),(H+h)/2+max(min(dy,9),-9)))
    return im,k
def caixa(im,x0,y0,x1,y1,cor=GRAF,al=.86,r=34):
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    if x1-x0<4 or y1-y0<4: return
    m=masc(x1-x0,y1-y0,r).point(lambda v:int(v*al)); im.paste(Image.new('RGB',(x1-x0,y1-y0),cor),(x0,y0),m)
def noplano(o,quad):   # leva um desenho plano para o papel da cena
    w,h=o.size; M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad)*2.048); return cv2.warpPerspective(np.array(o),M,(1024,1536),flags=cv2.INTER_AREA)
TX=[('que','Mesas escolares',50,75,215),('quantidade','Quantidade: 30',44,160,215),('data','Data: 12/03/2026',44,235,215),('deu','Entregue no prazo,',44,330,120),('certo','sem problemas',44,390,120)]
def papel(A,t):
    n=[x[1] for x in SEQ[FI] if t>=x[0]][-1]
    if n==2: return A
    a=np.array(A).astype(np.float32); b=np.float32(a.max(2)); s=b-a.min(2); pm=cv2.GaussianBlur(((b>150)&(s<34)).astype(np.float32),(0,0),1.2)
    o=Image.new('L',(720,620),0); d=ImageDraw.Draw(o)
    for w_,tx,f,y,x0 in TX:
        k=ease((t-at('n06',w_)+.1)/.35)
        if k>0: L=Image.new('L',o.size,0); ImageDraw.Draw(L).text((x0,y+40),tx,font=font(f,600),fill=230); L.paste(0,(int(60+620*k),0,720,620)); o=ImageChops.lighter(o,L)
    T=noplano(o,[(155,210),(385,270),(333,470),(90,415)]).astype(np.float32)/255
    if n==1:
        c=np.zeros((1536,1024),np.uint8); Q=[(253,231),(323,248),(284,430),(215,412)]; cv2.fillPoly(c,[(np.float32(Q)*2.048).astype(np.int32)],1); T[c>0]=0
        o=Image.new('L',(210,560),0); d=ImageDraw.Draw(o); d.text((105,250),'NOTA',font=font(56,600),fill=235,anchor='mm'); d.text((105,320),'FISCAL',font=font(50,600),fill=235,anchor='mm'); T=np.maximum(T,noplano(o,Q).astype(np.float32)/255)
    T=(T*pm)[...,None]; return Image.fromarray((a*(1-T)+np.float32([24,30,34])*T).astype(np.uint8))
def pj(x,y): return (x-PJ[0])*PJ[2],(y-PJ[1])*PJ[2]   # ponto do quadro 1024x1536 na tela
def rs_(v): return f'R$ {v:.0f} mil'
A3=Image.open('../../22-na-licit/aberto/telas/h_an3.png').convert('RGB'); q=3.527
_c=A3.crop(tuple(int(v*q) for v in (26,564,451,720))); R2=_c.resize((920,int(_c.height*920/_c.width)),Image.LANCZOS); R2.paste(BR,(0,0,920,40)); _r=Image.new('RGB',(970,R2.height+20),BR); _r.paste(R2,(20,0)); R2=_r
def marca(o,box,k):
    if k<=0: return o
    l=Image.new('RGB',o.size,BR); x0,y0,x1,y1=box; ImageDraw.Draw(l).rounded_rectangle((x0,y0,x0+(x1-x0)*k,y1),8,fill=LIM); return ImageChops.multiply(o,l)
def linhas(im,t,its,y0=1150):
    for i,(tt,a,b,ds) in enumerate(its):
        if t<tt: continue
        k=back((t-tt)/.3); y=y0+i*150+50*(1-k); caixa(im,50,y,W-50,y+134,LIM if ds else GRAF,.96 if ds else .86,30); d=ImageDraw.Draw(im); c=GRAF if ds else BR; d.text((95,y+67),a,font=font(44,600),fill=c,anchor='lm'); 
        if b=='v': d.ellipse((W-165,y+27,W-85,y+107),fill=LIM); d.line([(W-145,y+68),(W-130,y+84),(W-104,y+52)],fill=GRAF,width=11,joint='curve')
        else: d.text((W-95,y+67),b,font=font(52,600),fill=c,anchor='rm')
def etiqueta(im,x,y,txt,k,s=44,cor=GRAF,fg=BR): 
    if k>0: x,y=pj(x,y); pill(im,x,y,txt,s,fg,cor,k)
def quadro(t):
    im,k=plano(t); E=lambda s,p,d=.3,o=1:back((t-at(s,p,occ=o)+.08)/d) if t>=at(s,p,occ=o)-.08 else 0
    if k=='b1': pill(im,W/2,250,'Lei 14.133, art. 67',34,BR,(40,46,56),k=E('n02','atestado'))
    if k=='d3':
        a0=at('n04','te'); u=cl((t-a0)/(at('n04','seis')+.1-a0)); n=1+int(u*5); 
        if t>=a0: linhas(im,t,[(a0,'Fora das licitações',('até 6 anos' if u>=1 else f'{n} ano'+'s'*(n>1)),u>=1)],330)
        pill(im,W/2,250,'Lei 14.133, art. 156, § 5º',34,BR,(40,46,56),k=E('n04','seis'))
    if k=='g1': linhas(im,t,[(at('n07','200')-.1,'O edital quer','200 mesas',0),(at('n07','100')-.1,'Prova de até metade','100 mesas',1)],190); 
    if k=='g1': pill(im,W/2,560,'Lei 14.133, art. 67, § 2º',34,BR,(40,46,56),k=E('n07','metade'))
    if k=='g2': etiqueta(im,250,222,'100 mesas',ease((t-A_('n07','você'))/.3),46,LIM,GRAF); etiqueta(im,506,1356,'30',E('n07','30'),64)
    if k=='h1': linhas(im,t,[(at('n08','40')-.02,'Restaurante','40 mesas',0)],1235)
    if k=='h2': linhas(im,t,[(at('n08','35')-.02,'Escritório','35 mesas',0)],1235)
    if k=='h3':
        t0=A_('n08','com'); t5=at('n08','105')-.05; etiqueta(im,230,577,'100 mesas',ease((t-t0)/.3),46,LIM,GRAF); etiqueta(im,515,1405,'40',ease((t-t0)/.25),60); etiqueta(im,*((612,1200) if t<t5 else (515,1148)),'35',ease((t-t0-.12)/.25),60)
        if t>=t5: etiqueta(im,515,1022,'30',back((t-t5)/.3),60); pill(im,W/2,150,'40 + 35 + 30 = 105',58,GRAF,LIM,back((t-t5-.12)/.3))
    if k=='i1': pill(im,W/2,250,'Lei 14.133, art. 70, III',34,BR,(40,46,56),k=E('n09','compra'))
    if k=='l1':
        t0=SH[-1][0]; kk=ease((t-t0)/.35); b=im.resize((216,384)).filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BICUBIC); im=Image.blend(im,Image.blend(b,Image.new('RGB',(W,H),FLO),.62),kk)
        pill(im,W/2,360,'Resumo do edital',46,k=back((t-t0)/.3)); o=R2
        for box,tt in (((40,58,530,98),at('n12','atestado')),((40,110,864,152),at('n12','quê')-.3),((40,218,772,258),at('n12','quê')-.1),((40,267,304,306),at('n12','quê')+.05),((868,110,942,152),at('n12','quanto')-.45),((40,160,176,200),at('n12','quanto')-.35),((306,267,510,306),at('n12','quanto')-.2)): o=marca(o,box,ease((t-tt)/.35))
        z=1+.03*cl((t-t0)/(T0-t0)); o=o.resize((int(o.width*z),int(o.height*z)),Image.BICUBIC); cartao(im,o,W/2-o.width/2,600+1000*(1-ease((t-t0-.15)/.5)))
    return im
FIX={'"Ele':'ele','direito".':'direito.','Profissa':'Profissio','Licite,':'Licit,','Atestado':'atestado','Capacidade':'capacidade','Técnica.':'técnica.'}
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
ev=kit.eventos([('toque',at('n01','governo'),1),('ar',S['n02']+.05,1),('papel',at('n03','não'),1.1),('nota',at('n04','seis')+.1,.7),('carimbo',at('n05','assina')-.02,.8),('papel',at('n06','nota'),1),('nota_mi',at('n07','100'),.7),('papel',at('n08','40'),.9),('papel',at('n08','35'),.9),('nota_sol',at('n08','105'),1),('toque',at('n10','bancos')+.05,1),('clique',at('n11','trancada'),1),('nota_sol',at('n11','abre'),.9),('ar',SH[-1][0]+.2,.8),('fecho',T0+.1,1),('teclas',T0+A[0]+.2,.9),('nota_sol',T0+A[2],.9)])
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
