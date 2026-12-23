import sys; sys.path.insert(0,'..'); from monta_comum import *
BG=cenario('b.png'); BG2=cenario('c.png'); VM=(196,58,48)
def cartao(im,t,t0,y,h):
    y=y+300*(1-ease((t-t0)/0.35)); d=ImageDraw.Draw(im); d.rounded_rectangle((60,y,W-60,y+h),40,fill=SUP); return d,y
def onde(im,t,at):
    t0=at('t4','a'); im=BG(t0,t); d=ImageDraw.Draw(im); pill(d,W/2,290,'Onde está?',font(52,600)); tq=at('t4','quarta')-.4
    for i,(p,a,b,c) in enumerate((('certidão','Certidão','no e-mail dela',GRAF),('contrato','Contrato social','em alguma pasta',GRAF),('atestado','Atestado','ninguém achou',VM))):
        ti=at('t4',p)-.15
        if t<ti: continue
        d,y=cartao(im,t,ti,400+i*250,226); d.rounded_rectangle((112,y+48,212,y+178),14,fill=BR,outline=(196,203,213),width=4); [d.line((134,y+80+j*24,190,y+80+j*24),fill=(196,203,213),width=5) for j in range(4)]
        if i==2 and t>ti+.6: d.line((106,y+42,218,y+184),fill=VM,width=11)
        d.text((264,y+82),a,font=font(54,600),fill=GRAF,anchor='lm')
        if t>ti+.35: d.text((264,y+152),b,font=font(44),fill=c,anchor='lm')
    if t>=tq: k=back((t-tq)/.3); d.rounded_rectangle((60,1165,60+(W-120)*min(k,1),1320),44,fill=LIM); k>.85 and d.text((W/2,1242),'Proposta: até quarta',font=font(62,600),fill=GRAF,anchor='mm')
    return im
D=[('Certidão do FGTS','18/02'),('Certidão federal','30/04'),('Contrato social','sem validade'),('Atestado da obra','sem validade')]
def licit(im,t,at):
    t0=at('t7','agora'); im=BG2(t0,t); d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); tl=at('t7','documentos')-.1; tv=at('t7','validade')-.15; tq=at('t7','qualquer')-.1
    d,y=cartao(im,t,t0,340,cresce(t,(0,260),(tl,900),(tq,1060))); d.text((112,y+84),'Documentos da empresa',font=font(54,600),fill=GRAF,anchor='lm'); d.text((112,y+146),'Exemplo',font=font(34),fill=AP,anchor='lm')
    for i,(a,b) in enumerate(D):
        ti=tl+.14*i+.08
        if t<ti: continue
        yy=y+200+i*170+50*(1-back((t-ti)/.35)); d.rounded_rectangle((100,yy,W-100,yy+150),28,fill=BR,outline=(214,219,227),width=3); d.text((140,yy+75 if t<tv+.12*i else yy+50),a,font=font(44,600),fill=GRAF,anchor='lm')
        if t>=tv+.12*i: d.text((140,yy+106),('vale até ' if b[0].isdigit() else '')+b,font=font(38,600),fill=(196,92,38) if i==0 else FLO,anchor='lm')
    if t>=tq+.15: k=ease((t-tq-.15)/.3); d.rounded_rectangle((100,y+900,100+(W-200)*k,y+1015),34,fill=LIM); k>.9 and d.text((W/2,y+957),'Qualquer pessoa da equipe acha',font=font(44,600),fill=GRAF,anchor='mm')
    return im
S=[dict(k='l1',v='l1',pre=.25,pos=.15),dict(k='n2',v='n2',pos=.15),dict(k='l3',v='l3',pos=.3,zoom=(1.14,.35,.2)),dict(k='t4',tela=onde,pos=.35),dict(k='n5',v='n5',pos=.15),dict(k='l6',v='l6',pos=.3),dict(k='t7',tela=licit,pos=.3),dict(k='n8',v='n8',pos=.5)]
ev=lambda at,s,T0:[('papel',at('t4','certidão')+.05,1),('papel',at('t4','contrato'),1),('papel',at('t4','atestado'),1),('nota',at('t4','quarta')-.3,.9),('ar',s('t7')+.15,1),('papel',at('t7','documentos'),.9),('nota_mi',at('t7','validade'),.8),('nota_sol',at('t7','qualquer')+.1,.7)]
FX={'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','Licite,':'Licit,','Liciti':'Licit','Digite':'Digita','[riso]':'','[suspiro]':'','tava':'estava'}
if __name__=='__main__': monta(S,sys.argv[1] if len(sys.argv)>1 else 'Licit_Empresarios04_SoElaSabia_v1.mp4',ev,FX,{'nada','só','quarta','perdi','cabeça','validade','esquecendo'},0.08)
