# Motor do Por Dentro em stop motion por poses (tirado do #9). O episodio faz exec(A), define SH, SQ, CAM, IMP, quadro(t), FIX, EVS e faz exec(B).
from PIL import ImageFilter
VM=(226,72,60); SM=12; ALIAS={}; PARADO=(); LARGO=(); CAMP=((1.01,.5,.5),(1.06,.5,.47))
import cv2, numpy as np
def _q(k,n): b=ALIAS.get(k,k); r,b=b if isinstance(b,tuple) else ('',b); return f'{r}q/{b}.png' if n==0 else f'{r}p/{b}_{n}.png'
R_=lambda k,L:[(S[k]+t if isinstance(t,float) else at(k,t)-.05,n) for t,n in L]
A_=lambda k,p,o=1,d=-.04: at(k,p,occ=o)+d
PJ=[0,0,1]; PAPEL={}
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
    if mg.size and np.percentile(mg,97)>26: return pimg(k,b)   # gesto grande: corte seco de pose
    wa=cv2.remap(pimg(k,a),GX-F[...,0]*f,GY-F[...,1]*f,1,borderMode=1); wb=cv2.remap(pimg(k,b),GX-G[...,0]*(1-f),GY-G[...,1]*(1-f),1,borderMode=1)
    return wb if f>=.5 else wa
def boneco(i,k,t):
    L=SEQ[i]; tq_=math.floor(t*SM+1e-6)/SM; j=max(x for x in range(len(L)) if x==0 or tq_>=L[x][0]-1e-6); n=L[j][1]; kk=k
    if j and tq_-L[j][0]<1/SM: im=meio(kk,L[j-1][1],n,.4)
    elif j and tq_-L[j][0]<2/SM: im=meio(kk,L[j-1][1],n,.75)
    else: im=pimg(kk,n)
    # respiro do boneco: muda a cada 1/6 s, no maximo 2,5 px; cenario parado
    if kk not in PARADO:
        p=math.floor(t*6); m=masca(kk); dx=1.3*math.sin(p*2.1); dy=2.4*math.sin(p*.9)
        im=cv2.remap(im,GX+m*dx,GY+m*dy,1,borderMode=1)
    return Image.fromarray(im[...,::-1])
def plano(t):
    i=max(j for j,s in enumerate(SH) if t>=s[0]); a,k=SH[i]; b=SH[i+1][0] if i+1<len(SH) else T0; u=(t-a)/(b-a)
    A=boneco(i,k,t); A=PAPEL[k](A,t) if k in PAPEL else A; c=CAM.get(k,CAMP); z,cx,cy=[p+(r-p)*u for p,r in zip(*c)]; larg,alt=(1024,1820) if k in LARGO else (864,1536)
    if k in LARGO: A=Image.fromarray(cv2.copyMakeBorder(np.array(A),0,284,0,0,cv2.BORDER_REFLECT_101))   # cena larga: quadro inteiro na largura, chao estendido embaixo
    w=larg/z; h=alt/z; x=min(max(cx*1024-w/2,0),1024-w); y=min(max(cy*alt-h/2,0),alt-h); PJ[:]=[x,y,W/w]
    im=A.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))
    for ti,am in IMP:   # so dois impactos: madeira batendo na bancada e pilha caindo
        if 0<=t-ti<.3:
            e=am*(1-(t-ti)/.3)**2; dx=e*math.sin((t-ti)*70); dy=e*math.cos((t-ti)*60); g=1.012; w,h=W/g,H/g; im=im.resize((W,H),Image.BICUBIC,box=((W-w)/2+max(min(dx,5),-5),(H-h)/2+max(min(dy,9),-9),(W+w)/2+max(min(dx,5),-5),(H+h)/2+max(min(dy,9),-9)))
    return im,k
def caixa(im,x0,y0,x1,y1,cor=GRAF,al=.86,r=34):
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    if x1-x0<4 or y1-y0<4: return
    m=masc(x1-x0,y1-y0,r).point(lambda v:int(v*al)); im.paste(Image.new('RGB',(x1-x0,y1-y0),cor),(x0,y0),m)
def pj(x,y): return (x-PJ[0])*PJ[2],(y-PJ[1])*PJ[2]   # ponto do quadro 1024x1536 na tela
def linhas(im,t,its,y0=1150):
    for i,(tt,a,b,ds) in enumerate(its):
        if t<tt: continue
        k=back((t-tt)/.3); y=y0+i*150+50*(1-k); caixa(im,50,y,W-50,y+134,LIM if ds else GRAF,.96 if ds else .86,30); d=ImageDraw.Draw(im); c=GRAF if ds else BR; d.text((95,y+67),a,font=font(44,600),fill=c,anchor='lm'); 
        if b=='v': d.ellipse((W-165,y+27,W-85,y+107),fill=LIM); d.line([(W-145,y+68),(W-130,y+84),(W-104,y+52)],fill=GRAF,width=11,joint='curve')
        else: d.text((W-95,y+67),b,font=font(52,600),fill=c,anchor='rm')
def etiqueta(im,x,y,txt,k,s=44,cor=GRAF,fg=BR): 
    if k>0: x,y=pj(x,y); pill(im,x,y,txt,s,fg,cor,k)
def lei(im,txt,s,p,o=1): 
    if t_[0]>=at(s,p,occ=o)-.08: pill(im,W/2,250,txt,34,BR,(40,46,56),k=back((t_[0]-at(s,p,occ=o)+.08)/.3))
t_=[0]
def tinta(A,desenha):   # escreve no papel branco da cena, por baixo de dedos e objetos
    a=np.array(A).astype(np.float32); b=a.max(2); s=b-a.min(2); pm=cv2.GaussianBlur(((b>150)&(s<34)).astype(np.float32),(0,0),1.2); o=Image.new('L',(1024,1536),0); desenha(ImageDraw.Draw(o)); T=(np.array(o).astype(np.float32)/255*pm)[...,None]; return Image.fromarray((a*(1-T)+np.float32([24,30,34])*T).astype(np.uint8))
def pergunta(im,t,t0,q,ta,tb,tr,resp,tp,pag):   # cena final: pergunta ao edital, com resposta e pagina
    kk=ease((t-t0)/.35); b=im.resize((216,384)).filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BICUBIC); im=Image.blend(im,Image.blend(b,Image.new('RGB',(W,H),FLO),.7),kk); d=ImageDraw.Draw(im); pill(im,W/2,300,'profissiolicit.ai',46,k=back((t-t0)/.3))
    h=390+(440*ease((t-tr)/.28)); y=430+700*(1-ease((t-t0-.1)/.4)); d.rounded_rectangle((60,y,W-60,y+h),40,fill=SUP); d.text((112,y+84),'Pergunte ao edital',font=font(54,600),fill=GRAF,anchor='lm'); d.text((112,y+148),'Edital de exemplo',font=font(34),fill=AP,anchor='lm')
    n=int(len(q)*cl((t-ta)/(tb-ta))); f=font(44,500)
    if n: w=d.textlength(q,font=f)+76; d.rounded_rectangle((W-112-w,y+215,W-112,y+330),34,fill=FLO); d.text((W-74-w,y+272),q[:n],font=f,fill=BR,anchor='lm')
    if t>=tr+.12:
        yy=y+385+60*(1-back((t-tr-.12)/.35)); d.rounded_rectangle((112,yy,W-170,yy+390),34,fill=BR,outline=(214,219,227),width=3); [d.text((156,yy+80+i*70),l,font=font(48,600),fill=GRAF,anchor='lm') for i,l in enumerate(resp)]
        if t>=tp: k=back((t-tp)/.3); f=font(52,600); w=d.textlength(pag,font=f)+90; d.rounded_rectangle((156,yy+250,156+w*k,yy+350),50,fill=LIM); k>.8 and d.text((156+w/2,yy+300),pag,font=f,fill=GRAF,anchor='mm')
    return im
