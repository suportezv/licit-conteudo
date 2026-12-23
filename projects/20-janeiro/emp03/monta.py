import sys; sys.path.insert(0,'..'); from monta_comum import *
BG=cenario('b.png'); BG2=cenario('c.png')
def cartao(im,t,t0,y,h):
    y=y+300*(1-ease((t-t0)/0.35)); d=ImageDraw.Draw(im); d.rounded_rectangle((60,y,W-60,y+h),40,fill=SUP); return d,y
VM=(196,58,48)
def aperto(im,t,at):
    t0=at('t4','era'); im=BG(t0,t); d=ImageDraw.Draw(im); ts_=at('t4','seis')-.15; tg=at('t4','contratei')-.1; tq=at('t4','aluguei')-.1; td=at('t4','dinheiro')-.2; tm=at('t4','medição')-.4
    d,y=cartao(im,t,t0,300,440); d.text((112,y+78),'O prazo',font=font(50,600),fill=GRAF,anchor='lm'); cw=(W-224)/12; ta=at('t4','ano')
    for i in range(12):
        if t<t0+.05*i: continue
        c=LIM if t<ts_ or i<6 else (226,229,235); d.rounded_rectangle((112+cw*i+5,y+140,112+cw*(i+1)-5,y+260),14,fill=c); d.text((112+cw*(i+.5),y+200),str(i+1),font=font(34,600),fill=GRAF if c==LIM else (176,183,194),anchor='mm')
    if t<ts_: d.text((112,y+345),'obra de 12 meses',font=font(52,600),fill=GRAF,anchor='lm')
    else: d.line((112+cw*6,y+120,112+cw*6,y+280),fill=VM,width=10); d.text((112,y+345),'pra entregar em 6',font=font(60,600),fill=VM,anchor='lm')
    if t>=tg:
        d,y=cartao(im,t,tg,770,cresce(t,(0,250),(tq,360),(td,640))); d.text((112,y+72),'O caixa',font=font(50,600),fill=GRAF,anchor='lm')
        for i,(ti,a,b,c) in enumerate(((tg,'Gente','sai hoje',VM),(tq,'Máquina','sai hoje',VM),(td,'Pagamento','depois',FLO))):
            if t<ti+.1: continue
            yy=y+170+i*108; d.text((112,yy),a,font=font(46),fill=GRAF,anchor='lm'); k=back((t-ti-.1)/.3); f=font(42,600); w=d.textlength(b,font=f)+64; d.rounded_rectangle((W-112-w*k,yy-40,W-112,yy+40),40,fill=c); k>.85 and d.text((W-112-w/2,yy),b,font=f,fill=BR,anchor='mm')
        if t>=tm: k=ease((t-tm)/.3); d.rounded_rectangle((112,y+476,112+(W-224)*k,y+590),30,fill=LIM); k>.9 and d.text((W/2,y+533),'só a cada medição aprovada',font=font(46,600),fill=GRAF,anchor='mm')
    return im
def licit(im,t,at):
    t0=at('t7','por'); im=BG2(t0,t); d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); T=[at('t7','prazo')-.15,at('t7','garantia')-.2,at('t7','visita')-.2]
    d,y=cartao(im,t,t0,350,cresce(t,(0,330),(T[0],520),(T[1],760),(T[2],1000))); d.text((112,y+84),'Resumo do edital',font=font(56,600),fill=GRAF,anchor='lm'); d.text((112,y+150),'Edital de exemplo',font=font(34),fill=AP,anchor='lm')
    if t<T[0]: [d.rounded_rectangle((112,y+210+j*50,112+w,y+238+j*50),14,fill=(226,230,236)) for j,w in enumerate((620,480))]
    for i,(a,b) in enumerate((('Prazo da obra','6 meses'),('Garantia','5% do contrato'),('Visita','facultativa'))):
        if t<T[i]+.08: continue
        yy=y+220+i*244+60*(1-back((t-T[i]-.08)/.35)); d.rounded_rectangle((100,yy,W-100,yy+220),32,fill=LIM if i==0 else BR,outline=None if i==0 else (214,219,227),width=3); d.text((146,yy+68),a,font=font(40,600),fill=FLO if i==0 else AP,anchor='lm'); d.text((146,yy+146),b,font=font(64,600),fill=GRAF,anchor='lm')
    return im
S=[dict(k='j1',v='j1',pre=.3,pos=.2),dict(k='r2',v='r2',pos=.5),dict(k='j3',v='j3',pos=.35,zoom=(1.18,.3,.15)),dict(k='t4',tela=aperto,pos=.3),dict(k='r5',v='r5',pos=.15),dict(k='j6',v='j6',pos=.5),dict(k='t7',tela=licit,pos=.4),dict(k='j8',v='j8',pos=.4)]
ev=lambda at,s,T0:[('ar',s('t4')+.15,1),('toque',at('t4','seis'),1),('papel',at('t4','contratei'),1),('toque',at('t4','aluguei'),.9),('toque',at('t4','dinheiro'),.9),('nota',at('t4','medição')-.3,.8),('ar',s('t7')+.15,1),('nota_mi',at('t7','prazo'),.8),('toque',at('t7','garantia'),.9),('toque',at('t7','visita'),.9)]
FX={'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','Licite,':'Licit,','Liciti':'Licit','Digite':'Digita','[riso]':'','[suspiro]':''}
if __name__=='__main__': monta(S,sys.argv[1] if len(sys.argv)>1 else 'Licit_Empresarios03_GanheiEQuaseQuebrei_v1.mp4',ev,FX,{'ganhar','prazo','medição','caminhonete','primeiro'},0.08)
