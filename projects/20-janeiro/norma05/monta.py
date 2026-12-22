import sys; sys.path.insert(0,'..'); from monta_comum import *
LIN=[('Marca','obrigatória','informada',1,'marca'),('Modelo','obrigatório','informado',1,'modelo'),('Quantidade','40','40',1,'quantidade'),('Entrega','15 dias','30 dias',0,'prazo')]
def marca(d,x,y,ok,q):
    d.ellipse((x-34*q,y-34*q,x+34*q,y+34*q),fill=FLO if ok else AL)
    if q>.7: d.line([(x-15,y+1),(x-4,y+13),(x+17,y-12)],fill=LIM,width=8,joint='curve') if ok else [d.line((x-13,y-13,x+13,y+13),fill=BR,width=8),d.line((x-13,y+13,x+13,y-13),fill=BR,width=8)]
def confere(im,t,at):
    y0=700; k=ease((t-at('t3','depois'))/0.35); im=im.copy(); d=ImageDraw.Draw(im); yy=y0+120*(1-k)
    d.rounded_rectangle((60,yy,W-60,yy+670),40,fill=SUP); d.text((430,yy+62),'Edital',font=font(38,600),fill=AP,anchor='lm'); d.text((700,yy+62),'Proposta',font=font(38,600),fill=AP,anchor='lm')
    for i,(a,b,c,ok,p) in enumerate(LIN):
        y=yy+170+i*132; d.line((110,y-66,W-110,y-66),fill=(220,224,230),width=2); ta=at('t3',p)-0.05
        on=t>=ta; d.text((110,y),a,font=font(40,600),fill=GRAF if on else (178,184,194),anchor='lm')
        if on:
            q=back((t-ta)/0.3); f=font(36); d.text((430,y),b,font=f,fill=GRAF,anchor='lm'); d.text((700,y),c,font=font(36,500 if ok else 700),fill=GRAF if ok else AL,anchor='lm'); marca(d,W-128,y,ok,q)
    return im
REQ=[('Marca e modelo','obrigatórios na proposta','p. 18'),('Quantidade','40 unidades','p. 3'),('Prazo de entrega','15 dias','p. 22')]
def licit(im,t,at):
    d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); t0=at('e5','a'); k=ease((t-t0)/0.4); y=360+300*(1-k)
    d.rounded_rectangle((60,y,W-60,y+1010),40,fill=SUP); d.text((112,y+84),'O que o edital exige',font=font(52,600),fill=GRAF,anchor='lm'); d.text((112,y+150),'Edital de exemplo',font=font(32),fill=AP,anchor='lm')
    tx=at('e5','separa'); tp=at('e5','página')-0.25
    for i,(a,b,p) in enumerate(REQ):
        ta=tx+0.3*i
        if t<ta: continue
        q=back((t-ta)/0.35); yy=y+220+i*250+50*(1-q); d.rounded_rectangle((112,yy,W-112,yy+220),26,fill=BR,outline=(222,226,232),width=2)
        d.text((150,yy+72),a,font=font(46,600),fill=FLO,anchor='lm'); d.text((150,yy+146),b,font=font(36),fill=GRAF,anchor='lm')
        if t>=tp+0.1*i:
            q=back((t-tp-0.1*i)/0.3); f=font(36,600); w=d.textlength(p,font=f)+48; x1=W-150; d.rounded_rectangle((x1-w*q,yy+110,x1,yy+182),36,fill=LIM); q>.8 and d.text((x1-w/2,yy+146),p,font=f,fill=GRAF,anchor='mm')
    return im
S=[dict(k='e1',v='e1',pre=.25),dict(k='e2',v='e2',zoom=(1.12,.45,.2)),dict(k='t3',v='e3',off=0.2,tela=confere),dict(k='e4',v='e4'),dict(k='e5',tela=licit),dict(k='e6',v='e6',pos=.45)]
ev=lambda at,s,T0:[('papel',s('t3')+.25,1),('toque',at('t3','marca'),.8),('toque',at('t3','modelo'),.8),('toque',at('t3','quantidade'),.8),('carimbo',at('t3','prazo'),.7),('ar',s('e5')+.15,1),('papel',at('e5','separa'),.8),('nota',at('e5','página'),.8)]
if __name__=='__main__': monta(S,'Licit_DonaNorma05_PrimeiraCoisa_v1.mp4',ev,{'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','Liciti':'Licit','preço,':'preço'},{'preço','descrição','desclassificado','página'})
