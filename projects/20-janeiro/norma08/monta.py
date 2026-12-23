import sys; sys.path.insert(0,'..'); from monta_comum import *
BG=cenario('b.png',1.5); BG2=cenario('c.png',1.5)
def cartao(im,t,t0,y,h):
    y=y+300*(1-ease((t-t0)/0.35)); d=ImageDraw.Draw(im); d.rounded_rectangle((60,y,W-60,y+h),40,fill=SUP); return d,y
def visto(d,x,y,r,k):
    r*=k; d.ellipse((x-r,y-r,x+r,y+r),fill=LIM)
    if k>.8: d.line([(x-r*.42,y+r*.02),(x-r*.1,y+r*.34),(x+r*.45,y-r*.32)],fill=FLO,width=int(r*.2),joint='curve')
def tres(im,t,at):
    t0=at('t3','ela'); im=BG(t0,t); d=ImageDraw.Draw(im); pill(d,W/2,290,'O que ela fez',font(52,600))
    for i,(p,a,b) in enumerate((('leu','Leu o edital inteiro','todas as páginas'),('fez','Fez a conta antes','do lance, não durante'),('mandou','Documentos em dia','todos, na primeira vez'))):
        ti=at('t3',p)-.12
        if t<ti: continue
        d,y=cartao(im,t,ti,410+i*320,290); d.text((112,y+112),a,font=font(58,600),fill=GRAF,anchor='lm'); d.text((112,y+190),b,font=font(42),fill=AP,anchor='lm'); tv=ti+.5
        if t>=tv: visto(d,W-180,y+145,64,back((t-tv)/.3))
    return im
def atestado(im,t,at):
    t0=at('t5','e'); im=BG2(t0,t); tp=at('t5','próxima')-.35; d,y=cartao(im,t,t0,380,cresce(t,(0,690),(tp,960))); d.text((W/2,y+100),'Atestado de capacidade',font=font(56,600),fill=GRAF,anchor='mm'); d.text((W/2,y+164),'Exemplo',font=font(34),fill=AP,anchor='mm'); d.line((112,y+214,W-112,y+214),fill=(214,219,227),width=3)
    for i,(a,b) in enumerate((('Obra','reforma de escola'),('Serviço','telhado, piso e pintura'),('Resultado','entregue conforme o contrato'))):
        if t<t0+.2+.2*i: continue
        yy=y+280+i*126; d.text((112,yy),a,font=font(34),fill=AP,anchor='lm'); d.text((112,yy+50),b,font=font(46,600),fill=GRAF,anchor='lm')
    if t>=tp+.12:
        k=ease((t-tp-.12)/.3); d.rounded_rectangle((112,y+700,112+(W-224)*k,y+840),34,fill=LIM)
        if k>.9: d.text((W/2,y+770),'Já serve pra próxima',font=font(62,600),fill=GRAF,anchor='mm'); d.text((112,y+900),'Lei 14.133, art. 67, II',font=font(34),fill=AP,anchor='lm')
    return im
def licit(im,t,at):
    t0=at('t6','na'); im=BG(t0,t); d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); te=at('t6','cada')-.1; tp=at('t6','página')-.1; td=at('t6','documento')-.2; tv=at('t6','validade')-.1
    d,y=cartao(im,t,t0,340,cresce(t,(0,250),(te,640),(td,1060))); d.text((112,y+84),'O que o edital exige',font=font(54,600),fill=GRAF,anchor='lm'); d.text((112,y+148),'Edital de exemplo',font=font(34),fill=AP,anchor='lm')
    def bl(y0,ti,tt,a,b,c):
        if t<ti+.1: return
        yy=y0+60*(1-back((t-ti-.1)/.35)); d.rounded_rectangle((100,yy,W-100,yy+370),32,fill=BR,outline=(214,219,227),width=3); d.text((146,yy+72),a,font=font(36,600),fill=AP,anchor='lm'); d.text((146,yy+146),b,font=font(50,600),fill=GRAF,anchor='lm')
        if t>=tt: k=back((t-tt)/.3); f=font(52,600); w=d.textlength(c,font=f)+90; d.rounded_rectangle((146,yy+220,146+w*k,yy+320),50,fill=LIM); k>.85 and d.text((146+w/2,yy+270),c,font=f,fill=GRAF,anchor='mm')
    bl(y+210,te,tp,'Exigência','Atestado de reforma','página 14'); bl(y+630,td,tv,'Documento','Certidão do FGTS','vale até 18/02')
    return im
S=[dict(k='e1',v='e1',pre=.6,pos=.2),dict(k='e2',v='e2',pos=.2),dict(k='t3',tela=tres,pos=.3),dict(k='e4',v='e4',pos=.35),dict(k='t5',tela=atestado,pos=.4),dict(k='t6',tela=licit,pos=.3),dict(k='e7',v='e7',pre=.6,pos=.9,zoom=(1.35,.72,.5))]
ev=lambda at,s,T0:[('papel',at('t3','leu')+.1,1),('papel',at('t3','fez')+.1,1),('papel',at('t3','mandou')+.1,1),('ar',s('t5')+.15,1),('nota',at('t5','próxima')-.1,.9),('ar',s('t6')+.15,1),('toque',at('t6','página'),.9),('nota_mi',at('t6','validade'),.8)]
FX={'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','Licite,':'Licit,','Liciti':'Licit','Digite':'Digita'}
if __name__=='__main__': monta(S,sys.argv[1] if len(sys.argv)>1 else 'Licit_DonaNorma08_QuandoDaCerto_v1.mp4',ev,FX,{'primeira','regra','edital','conta','documentos','atestado','página','validade','papelada'},ritmo=1.15)
