# Na Licit: certidao valida hoje que vence antes da sessao (19/01). Tela real do app (recorte), sem nome de empresa nem de arquivo.
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from base import *
P=Peca(['n1','n2','n3','n4','n5','n6b']); at=P.at; S=P.S
# recorte da lista de documentos: linha do FGTS e vizinhas; nomes de arquivo trocados por texto neutro
C=Image.open('telas/h_fgts.png').convert('RGB').crop((66,1500,1600,3010)); q=1728/1040; r=lambda x0,y0,x1,y1:tuple(int(v) for v in (x0*q-66,y0*q-120,x1*q-66,y1*q-120))
from PIL import ImageDraw as _I; _d=_I.Draw(C); BRC=(255,255,255)
def tampa(x0,y0,x1,y1): _d.rectangle(r(x0,y0,x1,y1),fill=C.getpixel((int(600*q-66),int(140*q-120))) if 0 else BRC)
_d.rectangle(r(0+60,60,1100,102),fill=BRC); _d.rectangle(r(40,72,1100,196),fill=BRC)                # linha de cima (cortada)
tampa(524,506,960,545); tampa(524,836,960,876)                                                    # nomes de arquivo
_d.rectangle(r(962,60,1100,310),fill=BRC)                                                           # aba do chat sobre a lista
tB=S['n2']-.05; tV=at('n2','vence'); tS=at('n2','sessão'); tX=at('n2','não'); tC=S['n3']-.05; t5=at('n3','cinco'); tD=S['n4']-.05; tDoc=at('n4','documento'); tPr=at('n4','prazo'); tE=S['n5']-.05; tF=at('n5','fgts'); tA=at('n5','vence'); tG=S['n6b']-.05
VM=(226,72,60)
def cA(t):
    im,(x,y,e)=foto('../fotos/valida.png',1.0+.03*t,.47,.45); sombra(im); pill(im,W/2,215,'Na Licit',44)
    k=back((t-at('n1','válida')+.05)/.3); X_,Y_=(478-x)*e,(1010-y)*e
    if k>0:
        fim=t>=at('n1','dia')-.05; pill(im,X_,Y_,'Válida?' if fim else 'Válida hoje',64 if fim else 58,GRAF if not fim else BR,LIM if not fim else VM,k)
    return im
def cB(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); pill(im,W/2,230,'As três datas',46)
    y0=430; d.line((190,y0+90,190,y0+90+(860*ease((t-tB-.1)/.5))),fill=(70,102,88),width=14)
    for i,(ti,dia,a,c) in enumerate(((at('n2','19')-.1 if any(x['text'].startswith('19') for x in P.w('n2')) else at('n2','dezenove')-.1,'19/01','Hoje',LIM),(tV-.1,'02/02','A certidão vence',VM),(tS-.1,'04/02','A sessão',BR))):
        if t<ti: continue
        k=back((t-ti)/.35); y=y0+i*390; d.ellipse((190-54*k,y+90-54*k,190+54*k,y+90+54*k),fill=c); xx=300+80*(1-k); d.rounded_rectangle((xx,y-40,W-70,y+220),40,fill=SUP); d.text((xx+48,y+42),a,font=font(46),fill=AP,anchor='lm'); d.text((xx+48,y+136),dia,font=font(104,600),fill=GRAF,anchor='lm')
        if i==1 and t>=tX-.1: kk=back((t-tX+.1)/.3); d.rounded_rectangle((W-110-300*kk,y-4,W-110,y+76),42,fill=VM); kk>.85 and d.text((W-260,y+36),'2 dias antes',font=font(40,600),fill=BR,anchor='mm')
    return im
def cC(t):
    im=fundo(); d=ImageDraw.Draw(im); n5=t>=t5-.1; pill(im,W/2,230,'5 licitações ao mesmo tempo' if n5 else '1 licitação',46)
    D=[('28/01','02/02'),('04/02','02/02'),('30/01','02/02'),('12/02','02/02'),('01/02','02/02')]
    L=D if n5 else D[:1]
    for i,(a,b) in enumerate(L):
        ti=tC+.1 if not n5 else t5-.1+.09*i
        if t<ti: continue
        k=back((t-ti)/.3); y=370+i*220+50*(1-k); ruim=a[3:]=='02' and int(a[:2])>2; cor=VM if ruim and t>at('n3','deixa')-.1 else SUP; fg=BR if cor==VM else GRAF; d.rounded_rectangle((70,y,W-70,y+196),36,fill=cor); d.text((120,y+62),f'Licitação {i+1}',font=font(36,600),fill=fg if cor==VM else AP,anchor='lm'); d.text((120,y+134),f'sessão {a}',font=font(56,600),fill=fg,anchor='lm'); d.text((W-120,y+98),'certidão vence antes' if cor==VM else 'confere?',font=font(38,600),fill=fg if cor==VM else AP,anchor='rm')
    return im
def quadro(t,t0,rot,o,bg=FLO): im=fundo(bg); pill(im,W/2,190,rot,44); cartao(im,o,60,300+200*(1-ease((t-t0)/.45))); return im
def cD(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); pill(im,W/2,230,'profissiolicit.ai',46)
    for i,(ti,a,b) in enumerate(((tDoc-.15,'Documento','vale até 02/02'),(tPr-.15,'Edital','envio até 04/02'))):
        if t<ti: continue
        k=back((t-ti)/.35); y=430+i*470+80*(1-k); d.rounded_rectangle((70,y,W-70,y+340),44,fill=SUP); d.rounded_rectangle((120,y+70,270,y+270),16,fill=BR,outline=(196,203,213),width=5); [d.line((148,y+112+j*32,242,y+112+j*32),fill=(196,203,213),width=7) for j in range(4)]; d.text((330,y+120),a,font=font(46),fill=AP,anchor='lm'); d.text((330,y+206),b,font=font(66,600),fill=GRAF,anchor='lm')
    if t>=tPr+.15: k=back((t-tPr-.15)/.3); d.ellipse((W/2-70*k,835-70*k,W/2+70*k,835+70*k),fill=LIM); k>.8 and (d.line((W/2-26,820,W/2+26,820),fill=GRAF,width=12),d.line((W/2-26,850,W/2+26,850),fill=GRAF,width=12),d.line((W/2+18,800,W/2-18,870),fill=GRAF,width=12))
    return im
FG=r(70,205,960,420)
def cE(t):
    k=io((t-tF+.3)/1.1); w0=C.width; b0=(0,208,1450); b1=(130,208,1310)
    m=[(tA-.05,r(298,274,900,317),.6)]
    im=quadro(t,tE,'Lista de documentos do edital',camera(C,lerp(b0,b1,k),h=850,marcas=m,t=t))
    if t>=tA+.2: kk=back((t-tA-.2)/.35); pill(im,W/2,1330,'Vence antes do envio',62,BR,VM,kk)
    return im
def cF(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); pill(im,W/2,230,'Dá tempo',52)
    for i,(p,a,b) in enumerate((('tira','Tira a nova','no site da Caixa'),('põe','Põe no lugar','da que ia vencer'),('continua','Continua','na disputa'))):
        ti=at('n6b',p)-.12
        if t<ti: continue
        k=back((t-ti)/.35); y=380+i*370+80*(1-k); on=i==2; d.rounded_rectangle((70,y,W-70,y+330),44,fill=LIM if on else SUP); d.ellipse((130,y+95,270,y+235),fill=FLO); cx,cy=200,y+165
        if on: d.line([(cx-34,cy+2),(cx-10,cy+28),(cx+36,cy-26)],fill=LIM,width=15,joint='curve')
        else: d.text((cx,cy-2),str(i+1),font=font(80,600),fill=LIM,anchor='mm')
        d.text((320,y+130),a,font=font(64,600),fill=GRAF,anchor='lm'); d.text((320,y+214),b,font=font(42),fill=FLO if on else AP,anchor='lm')
    return im
CEN=[(0,cA),(tB,cB),(tC,cC),(tD,cD),(tE,cE),(tG,cF)]
ev=[('nota_mi',at('n1','válida'),.7),('ar',tB+.15,1),('toque',tV,1),('toque',tS,1),('nota',tX,.9),('ar',tC+.15,1),('papel',t5,1),('ar',tD+.1,1),('papel',tDoc,.9),('papel',tPr,.9),('ar',tE+.15,1),('nota',tA,.9),('ar',tG+.15,1)]+[('papel',at('n6b',p),.9) for p in ('tira','põe')]+[('nota_sol',at('n6b','continua'),.9)]
FIX={'Proficio':'Profissio','Licite,':'Licit,','hoje':'hoje.','e':'e'}
FIX.pop('e')
if __name__=='__main__': print({k:round(v,2) for k,v in S.items()},round(P.T0,2)); render(P,CEN,ev,FIX,'Licit_NaLicit_ValidaHoje_v1.mp4',[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
