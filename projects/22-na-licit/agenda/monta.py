# Na Licit: a semana com seis sessoes e a certidao no meio (26/01). Tela real da agenda; orgao, numero e valor retirados na captura.
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from base import *
P=Peca(['n1','n2','n3','n4','n5','n6b']); at=P.at; S=P.S
C=Image.open('telas/semana.png').convert('RGB'); r=lambda *v:tuple(x*2 for x in v)
VM=(226,72,60); LN=(196,203,213)
tB=S['n2']-.05; tSeg=at('n2','duas'); tTer=at('n2','depois'); tSex=at('n2','sexta')
tC=S['n3']-.05; tCe=at('n3','certidão'); tAf=at('n3','afetava')
tD=S['n4']-.05; tP1=at('n4','sessões'); tP2=at('n4','certidões'); tNao=at('n4','não')
tE=S['n5']-.05; tDa=at('n5','data'); tVa=at('n5','validade'); tQ=at('n5','quanto'); tF=S['n6b']-.05; tPr=at('n6b','primeiro')
SES=[('Seg','8h'),('Seg','9h'),('Ter','10h30'),('Qua','9h'),('Qui','9h'),('Sex','9h')]
t6=at('n1','seis'); NT=[t6+.12+.24*i for i in range(6)]; POS=[(500,455),(655,440),(815,430),(545,625),(705,615),(865,600)]
def cA(t):
    im,(x,y,e)=foto('../fotos/agenda.png',1.0+.035*t,.55,.5); sombra(im); pill(im,W/2,215,'Na Licit',44); d=ImageDraw.Draw(im)
    for i,(ti,(px,py),(a,b)) in enumerate(zip(NT,POS,SES)):
        if t<ti: continue
        k=back((t-ti)/.28); X_,Y_=(px-x)*e,(py-y)*e; s=88*k*(1+.5*(1-cl((t-ti)/.28))); d.rounded_rectangle((X_-s+6,Y_-s*.85+10,X_+s+6,Y_+s*.85+10),6,fill=(150,150,146)); d.rounded_rectangle((X_-s,Y_-s*.85,X_+s,Y_+s*.85),6,fill=LIM)
        if k>.7: d.text((X_,Y_-26),a,font=font(46,600),fill=FLO,anchor='mm'); d.text((X_,Y_+30),b,font=font(46,600),fill=GRAF,anchor='mm')
    return im
def martelo(d,x,y,c,s=1): d.line((x-24*s,y+24*s,x+6*s,y-6*s),fill=c,width=int(9*s)); d.line((x-10*s,y-16*s,x+16*s,y+10*s),fill=c,width=int(17*s)); d.line((x-2*s,y-26*s,x+26*s,y+2*s),fill=c,width=int(7*s))
def cB(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); pill(im,W/2,215,'7 a 11 de dezembro',46)
    D=[('Seg','7',['08:00','09:00']),('Ter','8',['10:30']),('Qua','9',['09:00']),('Qui','10',['09:00']),('Sex','11',['09:00'])]; T=[[tSeg-.05,tSeg+.3]]+[[tTer+(tSex-tTer)*j/3.] for j in range(4)]
    for i,(a,n,hs) in enumerate(D):
        y=340+i*236+1500*(1-ease((t-tB-.1-.55*i)/.45)); d.rounded_rectangle((60,y,W-60,y+212),36,fill=(48,78,65)); d.text((104,y+66),a,font=font(40,600),fill=LIM,anchor='lm'); d.text((102,y+138),n,font=font(78,600),fill=BR,anchor='lm')
        for j,(h,ti) in enumerate(zip(hs,T[i])):
            if t<ti: continue
            k=back((t-ti)/.3); w=370 if len(hs)==2 else 760; x=252+j*390; cx=x+w/2; d.rounded_rectangle((cx-w/2*k,y+106-84*k,cx+w/2*k,y+106+84*k),28,fill=SUP)
            if k>.8: martelo(d,x+62,y+106,FLO); d.text((x+116,y+106),h,font=font(60,600),fill=GRAF,anchor='lm'); w>400 and d.text((x+w-40,y+106),'sessão',font=font(40),fill=AP,anchor='rm')
    return im
def cC(t):
    im=fundo(); d=ImageDraw.Draw(im); pill(im,W/2,215,'Agenda da Licit',44); k=io((t-tCe+.3)/1.0)
    o=camera(C,lerp((0,1244,1592),(520,1262,960),k),h=580,marcas=[(tAf-.05,r(284,796,508,828),.5)],t=t); cartao(im,o,60,320+200*(1-ease((t-tC)/.45)))
    if t>=tAf-.05:
        for i in range(22):
            ti=tAf+.045*i
            if t<ti: continue
            q=back((t-ti)/.25); cx=112+(i%8)*122+(122 if i>=16 else 0); cy=1040+(i//8)*172; w,h=46*q,62*q; d.rounded_rectangle((cx-w,cy-h,cx+w,cy+h),12,fill=VM)
            if q>.85: [d.line((cx-24,cy-22+22*j,cx+(24 if j<2 else 4),cy-22+22*j),fill=BR,width=7) for j in range(3)]
    return im
def plan(d,y,t0,t,nome,L,c):
    k=back((t-t0)/.35); 
    if t<t0: return
    y+=90*(1-k); d.rounded_rectangle((90,y,W-90,y+500),30,fill=BR); d.rounded_rectangle((90,y,W-90,y+96),30,fill=c); d.rectangle((90,y+60,W-90,y+96),fill=c); d.text((130,y+48),nome,font=font(44,600),fill=GRAF if c==LIM else BR,anchor='lm')
    for i,(a,b) in enumerate(L):
        yy=y+96+i*101; i and d.line((90,yy,W-90,yy),fill=LN,width=3); d.text((130,yy+50),a,font=font(42),fill=GRAF,anchor='lm'); d.text((W-130,yy+50),b,font=font(42,600),fill=GRAF,anchor='rm')
    d.line((640,y+96,640,y+488),fill=LN,width=3)
def cD(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); pill(im,W/2,215,'Duas planilhas',46)
    plan(d,330,tP1-.2,t,'Sessões',[('Concorrência','07/12'),('Pregão','07/12'),('Concorrência','08/12'),('Pregão','09/12')],LIM); plan(d,950,tP2-.2,t,'Certidões',[('Federal','14/03'),('FGTS','08/12'),('Trabalhista','22/02'),('Municipal','30/01')],(89,97,110))
    if t>=tP2+.35:
        a=t>=tNao-.05; c=VM if a else BR; k=back((t-tNao+.05)/.3) if a else 1; [d.line((W/2,832+j*24,W/2,846+j*24),fill=c,width=10) for j in range(5)]
        if a: q=62*k; d.ellipse((W/2-q,890-q,W/2+q,890+q),fill=VM); k>.7 and (d.line((W/2-24,866,W/2+24,914),fill=BR,width=13),d.line((W/2+24,866,W/2-24,914),fill=BR,width=13))
    return im
def cE(t):
    im=fundo(FLO); pill(im,W/2,190,'Tudo na mesma agenda',46); b=lerp((0,0,1500),(0,60,1400),io((t-tDa+.5)/.8)); b=lerp(b,(0,1244,1500),io((t-tVa+.65)/.75)); b=lerp(b,(0,2160,1480),io((t-tQ+.75)/.85))
    M=[(tDa,r(284,184,510,214),.5),(tDa+.25,r(284,454,510,484),.5),(tVa,r(284,682,708,716),.5),(tVa+.3,r(284,722,454,754),.35)]+[(tQ+.18*i,r(284,a,428,a+34),.35) for i,a in enumerate((1337,1607,1879))]
    cartao(im,camera(C,b,h=1190,marcas=M,t=t),60,290+200*(1-ease((t-tE)/.45))); return im
def cF(t):
    im=fundo(); d=ImageDraw.Draw(im); pill(im,W/2,215,'Segunda, 7 de dezembro',46)
    for i,(h,a,b) in enumerate((('08:00','Concorrência','48% pronto'),('09:00','Pregão eletrônico','50% pronto'),('Amanhã','FGTS vence','Afeta 22 licitações'))):
        ti=tF+.12+.22*i
        if t<ti: continue
        k=back((t-ti)/.35); y=360+i*380+80*(1-k); on=i==0 and t>=tPr-.05; d.rounded_rectangle((60,y,W-60,y+346),44,fill=LIM if on else SUP); d.text((110,y+82),h,font=font(48,600),fill=VM if i==2 else FLO,anchor='lm'); d.text((110,y+172),a,font=font(68,600),fill=GRAF,anchor='lm'); d.text((110,y+262),b,font=font(44),fill=FLO if on else AP,anchor='lm')
        if on: q=back((t-tPr+.05)/.3); s=74*q; d.ellipse((W-190-s,y+173-s,W-190+s,y+173+s),fill=FLO); q>.7 and d.text((W-190,y+171),'1',font=font(88,600),fill=LIM,anchor='mm')
    return im
CEN=[(0,cA),(tB,cB),(tC,cC),(tD,cD),(tE,cE),(tF,cF)]
ev=[('papel',NT[0],.8),('papel',NT[2],.7),('papel',NT[4],.7),('ar',tB+.15,1),('toque',tSeg,1),('toque',tSeg+.35,.9)]+[('toque',tTer+(tSex-tTer)*j/3.+.05,.9) for j in range(4)]+[('ar',tC+.15,1),('nota',tAf,.9),('ar',tD+.1,1),('papel',tP2-.1,.9),('nota_mi',tNao,.8),('ar',tE+.15,1),('toque',tDa,.8),('toque',tVa,.8),('toque',tQ,.8),('ar',tF+.15,1),('nota_sol',tPr,.9)]
FIX={'Proficio':'Profissio','Profício':'Profissio','Licite,':'Licit,','Licite':'Licit'}
if __name__=='__main__': print({k:round(v,2) for k,v in S.items()},round(P.T0,2)); render(P,CEN,ev,FIX,'Licit_NaLicit_Agenda_v1.mp4',[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
