import sys; sys.path.insert(0,'..'); from monta_comum import *
BG=cenario('b.png'); BG2=cenario('d.png')
def cartao(im,t,t0,y,h):
    y=y+300*(1-ease((t-t0)/0.35)); d=ImageDraw.Draw(im); d.rounded_rectangle((60,y,W-60,y+h),40,fill=SUP); return d,y
def deserta(im,t,at):
    t0=at('t3','quando'); im=BG(t0,t); d,y=cartao(im,t,t0,420,820); d.text((112,y+84),'Ata da sessão',font=font(54,600),fill=GRAF,anchor='lm'); d.text((112,y+148),'Exemplo: telhado da creche',font=font(34),fill=AP,anchor='lm')
    for i,(a,b) in enumerate((('Abertura','9h00'),('Propostas recebidas','0'),('Lances','0'))):
        if t<t0+.15+.22*i: continue
        yy=y+250+i*120; d.line((112,yy+58,W-112,yy+58),fill=(222,226,233),width=3); d.text((112,yy),a,font=font(44),fill=GRAF,anchor='lm'); d.text((W-112,yy),b,font=font(60,600),fill=GRAF,anchor='rm')
    ta=at('t3','deserta')-.05
    if t>=ta:
        k=cl((t-ta)/.12); z=1.7-.7*k; c=Image.new('RGBA',(820,230),(0,0,0,0)); q=ImageDraw.Draw(c); q.rounded_rectangle((8,8,812,222),30,outline=(196,58,48,255),width=13); q.text((410,115),'DESERTA',font=font(140,700),fill=(196,58,48,255),anchor='mm'); c=c.rotate(8,expand=True,resample=Image.BICUBIC); c=c.resize((int(c.width*z),int(c.height*z))); c.putalpha(c.getchannel('A').point(lambda v:int(v*k))); im.paste(c,(int(W/2-c.width/2),int(1090-c.height/2)),c)
    return im
def caminhos(im,t,at):
    t0=at('t4','aí'); im=BG(t0,t); d=ImageDraw.Draw(im); tp=at('t4','publica')-.1; tc=at('t4','contrata')-.1; tm=at('t4','mesmas')-.1
    pill(d,W/2,300,'E agora?',font(52,600))
    if t>=tp: d,y=cartao(im,t,tp,430,330); d.ellipse((112,y+95,252,y+235),fill=FLO); d.text((182,y+163),'1',font=font(84,600),fill=LIM,anchor='mm'); d.text((300,y+130),'Publica de novo',font=font(58,600),fill=GRAF,anchor='lm'); d.text((300,y+206),'com prazo novo',font=font(42),fill=AP,anchor='lm')
    if t>=tc:
        d,y=cartao(im,t,tc,800,cresce(t,(0,330),(tm,530))); d.ellipse((112,y+95,252,y+235),fill=FLO); d.text((182,y+163),'2',font=font(84,600),fill=LIM,anchor='mm'); d.text((300,y+130),'Contrata direto',font=font(58,600),fill=GRAF,anchor='lm'); d.text((300,y+206),'sem nova licitação',font=font(42),fill=AP,anchor='lm')
        if t>=tm+.15: k=ease((t-tm-.15)/.3); d.rounded_rectangle((112,y+300,112+(W-224)*k,y+400),28,fill=LIM); k>.9 and d.text((W/2,y+350),'nas mesmas condições',font=font(52,600),fill=GRAF,anchor='mm'); k>.9 and d.text((112,y+462),'Lei 14.133, art. 75, III, a. Até 1 ano.',font=font(34),fill=AP,anchor='lm')
    return im
L=[('Telhado de creche','Obra','28/01'),('Pintura de escola','Reforma','02/02'),('Piso do posto de saúde','Reforma','05/02'),('Muro do cemitério','Obra','11/02')]
def licit(im,t,at):
    t0=at('t6','na'); im=BG2(t0,t); d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); tl=at('t6','licitações')-.1; tp=at('t6','prazo')-.15
    d,y=cartao(im,t,t0,340,cresce(t,(0,280),(tl,1010))); d.text((112,y+84),'Abertas pra sua empresa',font=font(54,600),fill=GRAF,anchor='lm'); d.text((112,y+148),'Lista de exemplo',font=font(34),fill=AP,anchor='lm')
    for i,(a,b,c) in enumerate(L):
        ti=tl+.16*i+.1
        if t<ti: continue
        yy=y+210+i*192+60*(1-back((t-ti)/.35)); d.rounded_rectangle((100,yy,W-100,yy+170),28,fill=BR,outline=(214,219,227),width=3); d.text((140,yy+60),a,font=font(44,600),fill=GRAF,anchor='lm'); d.text((140,yy+118),b,font=font(36),fill=AP,anchor='lm')
        tq=tp+.14*i
        if t>=tq: k=back((t-tq)/.3); w=230*k; d.rounded_rectangle((W-130-w,yy+84,W-130,yy+148),32,fill=LIM); k>.85 and d.text((W-245,yy+116),'até '+c,font=font(36,600),fill=GRAF,anchor='mm')
    return im
S=[dict(k='e1',v='e1',pre=.5,pos=.35),dict(k='e2',v='e2',zoom=(1.08,.5,.2)),dict(k='t3',tela=deserta,pos=.35),dict(k='t4',tela=caminhos,pos=.3),dict(k='e5',v='e5',pos=.4),dict(k='t6',tela=licit),dict(k='e7',v='e7',pos=.6)]
ev=lambda at,s,T0:[('ar',s('t3')+.15,1),('carimbo',at('t3','deserta')+.07,1),('papel',at('t4','publica'),1),('papel',at('t4','contrata'),1),('nota',at('t4','mesmas')+.1,.8),('ar',s('t6')+.15,1),('papel',at('t6','licitações'),.9),('nota_mi',at('t6','prazo'),.8)]
FX={'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','Licite,':'Licit,','Liciti':'Licit','Digite':'Digita','apareceu':'apareceu','"Eu':'“Eu','sabendo".':'sabendo”.'}
if __name__=='__main__': monta(S,sys.argv[1] if len(sys.argv)>1 else 'Licit_DonaNorma07_NinguemApareceu_v1.mp4',ev,FX,{'ninguém','deserta','prazo','sabendo'},ritmo=1.15)
