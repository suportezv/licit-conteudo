# Carrosseis de 19/01 (edital errado) e 26/01 (quem faz o que). python3 gera.py -> out/
import os,sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'../22-na-licit'); from base import *
W,H=1080,1350; CZ=(214,222,218)
def f(bg):
    g=grade.crop((0,0,W,H)); im=Image.new('RGB',(W,H),bg); im.paste(g,(0,0),g); return im
def pag(d,i,n,c=BR): d.text((W-80,96),f'{i}/{n}',font=font(34,600),fill=c,anchor='rm')
def quebra(d,t,fo,w):
    o=['']
    for x in t.split(' '):
        if d.textlength((o[-1]+' '+x).strip(),font=fo)>w: o.append('')
        o[-1]=(o[-1]+' '+x).strip()
    return o
def txt(d,x,y,t,s,w,fill,pe=500,ent=1.32):
    fo=font(s,pe)
    for p in t.split('\n'):
        for l in quebra(d,p,fo,w): d.text((x,y),l,font=fo,fill=fill,anchor='lm'); y+=s*ent
    return y
def capa(foto_,topo,l1,l2,sub,n,out,dy=60):
    p=Image.open(foto_).convert('RGB'); e=W/p.width; p=p.resize((W,int(p.height*e)),Image.LANCZOS).crop((0,dy,W,dy+H)); g=Image.new('L',(1,H)); g.putdata([int(max(cl((300-y)/300)*140,cl((y-560)/420)*242)) for y in range(H)]); p.paste(Image.new('RGB',(W,H),GRAF),(0,0),g.resize((W,H)))
    d=ImageDraw.Draw(p); fo=font(38,600); w=d.textlength(topo,font=fo); d.rounded_rectangle((80,62,80+w+64,134),36,fill=LIM); d.text((112,98),topo,font=fo,fill=GRAF,anchor='lm'); pag(d,1,n)
    d.text((80,960),l1,font=font(98 if len(l1)<18 else 86,600),fill=BR,anchor='lm'); w=d.textlength(l2,font=font(98,600)); d.rounded_rectangle((80,1026,80+w+64,1160),40,fill=LIM); d.text((112,1091),l2,font=font(98,600),fill=GRAF,anchor='lm'); d.text((80,1240),sub,font=font(40),fill=BR,anchor='lm'); d.polygon([(W-120,1218),(W-80,1240),(W-120,1262)],fill=LIM); p.save(f'out/{out}-01.png')
def fecho(i,n,ls,sub,out,desenho=None):
    im=f(LIM); d=ImageDraw.Draw(im); pag(d,i,n,FLO); y=250
    for l in ls: d.text((80,y),l,font=font(92,600),fill=GRAF,anchor='lm'); y+=116
    if desenho: desenho(im,d,y+20)
    y=txt(d,80,1060,sub,46,920,GRAF,600); d.text((80,y+16),'Digite o CNPJ. Grátis.',font=font(46),fill=FLO,anchor='lm'); d.text((80,1270),'Licit',font=font(56,600),fill=GRAF,anchor='lm'); d.text((W-80,1270),'Link na bio',font=font(38,600),fill=FLO,anchor='rm'); im.save(f'out/{out}-{i:02d}.png')
def tit(im,i,n,t,rot,bg):
    d=ImageDraw.Draw(im); pag(d,i,n); d.text((80,190),rot,font=font(36,600),fill=LIM,anchor='lm'); return txt(d,80,280,t,76,920,BR,600,1.2),d
# ---------------- 1. edital errado
N=8; o='edital'; capa('fotos/edital.png','Por Dentro','O edital está errado.','E agora?','Peça a correção: prazo e modelo pronto',N,o,20)
im=f(FLO); y,d=tit(im,2,N,'Tem dois pedidos.\nEscolha o seu.','Qual usar',FLO)
for y0,a,b,c in ((450,'Esclarecimento','Quando a regra está confusa.','“O item aceita marca equivalente?”'),(810,'Impugnação','Quando a regra está errada ou fecha a porta sem motivo.','“O edital exige atestado do total. A lei permite pedir até metade.”')):
    hh=330 if a[0]=='E' else 460; d.rounded_rectangle((60,y0,W-60,y0+hh),40,fill=SUP); d.text((112,y0+80),a,font=font(58,600),fill=GRAF,anchor='lm'); yy=txt(d,112,y0+156,b,40,840,AP); d.rounded_rectangle((112,yy-6,126,y0+hh-44),6,fill=LIM); txt(d,150,yy+26,c,40,790,FLO,600)
im.save(f'out/{o}-02.png')
im=f(GRAF); y,d=tit(im,3,N,'Até 3 dias úteis antes da abertura.','O prazo',GRAF); d.rounded_rectangle((60,500,W-60,1210),40,fill=SUP); cw=(W-224)/7
for i,s in enumerate('STQQSSD'): d.text((112+cw*(i+.5),566),s,font=font(36,600),fill=AP,anchor='mm')
for n in range(18,32):
    l,c=divmod(n-18,7); cx=112+cw*(c+.5); cy=700+l*200; b=(cx-cw/2+6,cy-88,cx+cw/2-6,cy+88); bg,fg=(232,235,240) if c>4 else BR,(176,183,194) if c>4 else GRAF; sub=''
    if n==27: bg,fg,sub=GRAF,BR,'sessão'
    if n in (26,25,22): bg=LIM; sub={26:'1',25:'2',22:'3'}[n]
    if n==22: d.rounded_rectangle((b[0]-8,b[1]-8,b[2]+8,b[3]+8),26,fill=FLO)
    d.rounded_rectangle(b,20,fill=bg); d.text((cx,cy-22 if sub else cy),str(n),font=font(46,600),fill=fg,anchor='mm'); sub and d.text((cx,cy+42),sub,font=font(28 if n==27 else 36,600),fill=LIM if n==27 else FLO,anchor='mm')
d.rounded_rectangle((112,1040,W-112,1170),30,fill=FLO); d.text((W/2,1105),'Último dia: sexta, 22 de janeiro',font=font(44,600),fill=LIM,anchor='mm'); d.text((80,1275),'Exemplo com sessão em 27/01. Lei 14.133, art. 164.',font=font(32),fill=CZ,anchor='lm'); im.save(f'out/{o}-03.png')
def modelo(i,rot,t,cab,ps,bg):
    im=f(bg); y,d=tit(im,i,N,t,rot,bg); d.rounded_rectangle((60,y+10,W-60,1230),36,fill=BR); d.rectangle((60,y+46,76,1190),fill=LIM); y+=74; y=txt(d,120,y,cab,36,840,AP,600)+18
    for p in ps:
        x=120; fo=font(39,500)
        for w in p.split(' '):
            k=w.startswith('_'); w=w.replace('_',' ').strip() if k else w; f_=font(39,600) if k else fo; L=d.textlength(w,font=f_)
            if x+L>W-120: x=120; y+=54
            if k: d.rounded_rectangle((x-6,y-25,x+L+6,y+25),8,fill=(214,248,199))
            d.text((x,y),w,font=f_,fill=GRAF,anchor='lm'); x+=L+11
        y+=54+20
    print(i,'fim',round(y)); d.text((80,1285),'Troque o que está em verde.',font=font(34),fill=CZ,anchor='lm'); im.save(f'out/{o}-{i:02d}.png')
modelo(4,'Modelo 1, para copiar','Pedido de esclarecimento','À pregoeira ou ao agente de contratação',['Ref.: _Pregão_nº_000/2027','A _nome_da_empresa pede esclarecimento sobre o item _5.2 da página _18 do edital.','O texto diz: _“copiar_o_trecho”.','Nossa dúvida: _o_produto_equivalente _de_outra_marca_será_aceito?','Pedimos resposta por escrito, com base no art. 164 da Lei 14.133.','_Nome,_CNPJ,_contato_e_data'],FLO)
modelo(5,'Modelo 2, para copiar','Impugnação do edital','À pregoeira ou ao agente de contratação',['Ref.: _Pregão_nº_000/2027','A _nome_da_empresa impugna o item _9.4 da página _22 do edital.','O item exige: _“atestado_de_100%_da_quantidade”.','A regra contraria: _art._67,_§_2º,_da_Lei_14.133,_que_limita_a_50%.','Pedimos a correção do item e, se ela mudar as propostas, novo prazo.','_Nome,_CNPJ,_contato_e_data'],GRAF)
im=f(FLO); y,d=tit(im,6,N,'Depois que você envia','O que acontece',FLO)
for i,(a,b) in enumerate((('A resposta tem prazo','Até 3 dias úteis, e no máximo até o último dia útil antes da abertura.'),('Ela é pública','Sai na página oficial, para todos os concorrentes.'),('O prazo pode recomeçar','Se a mudança afetar as propostas, o edital é publicado de novo, com os mesmos prazos.'))):
    y0=370+i*(270 if i<2 else 270); d.rounded_rectangle((60,y0,W-60,y0+(250 if i<2 else 310)),36,fill=SUP); d.ellipse((104,y0+70,224,y0+190),fill=LIM); d.text((164,y0+130),str(i+1),font=font(66,600),fill=GRAF,anchor='mm'); d.text((268,y0+66),a,font=font(46,600),fill=GRAF,anchor='lm'); txt(d,268,y0+130,b,36,690,AP)
d.text((80,1290),'Lei 14.133, art. 164 e art. 55, § 1º',font=font(32),fill=CZ,anchor='lm'); im.save(f'out/{o}-06.png')
im=f(GRAF); y,d=tit(im,7,N,'O que enfraquece o seu pedido','Evite',GRAF); 
for i,(a,b) in enumerate((('Reclamar por telefone','Só o que está escrito vale.'),('Falar do edital inteiro','Aponte o item e a página.'),('Dizer só que é injusto','Mostre qual regra foi quebrada.'),('Deixar pro último dia','O portal pode cair. Mande antes.'))):
    y0=440+i*205; d.rounded_rectangle((60,y0,W-60,y0+184),32,fill=(34,39,50)); cx,cy=150,y0+92; d.ellipse((cx-46,cy-46,cx+46,cy+46),fill=(226,72,60)); [d.line((cx-18,cy-18*s,cx+18,cy+18*s),fill=BR,width=11) for s in (1,-1)]; d.text((236,y0+64),a,font=font(46,600),fill=BR,anchor='lm'); d.text((236,y0+126),b,font=font(38),fill=LIM,anchor='lm')
im.save(f'out/{o}-07.png')
def dq(im,d,y): d.rounded_rectangle((60,y,W-60,y+330),40,fill=SUP); d.rounded_rectangle((250,y+44,W-112,y+148),34,fill=FLO); d.text((W-150,y+96),'O item 9.4 pede quantos %?',font=font(40),fill=BR,anchor='rm'); d.rounded_rectangle((112,y+182,640,y+286),34,fill=BR,outline=(214,219,227),width=3); d.text((150,y+234),'100%.',font=font(42,600),fill=GRAF,anchor='lm'); d.rounded_rectangle((300,y+200,612,y+268),34,fill=LIM); d.text((456,y+234),'página 22',font=font(40,600),fill=GRAF,anchor='mm')
fecho(8,N,('Pra achar o erro,','é preciso ler tudo.','Ou perguntar.'),'Na Licit, você pergunta ao edital e a resposta vem com a página.',o,dq)
# ---------------- 2. quem faz o que
o='quem'; capa('fotos/quem.png','Na Licit','Quem faz','o quê?','A Licit organiza. A sua empresa decide.',N,o,120)
E=[('Encontrar',['Mostra as licitações abertas','Compara com o que você vende','Traz valor, prazo e cidade'],['Decide se vale olhar']),('Analisar',['Resume o edital','Lista as exigências','Mostra a página de cada uma'],['Confere na página','Decide se participa']),('Preparar',['Guarda os documentos','Mostra o que vence antes','Separa o que falta'],['Calcula o preço','Revisa e envia a proposta']),('Acompanhar',['Põe a sessão na agenda','Avisa o que está pendente'],['Dá os lances','Responde à pregoeira']),('Conferir',['Guarda o resultado','Mantém o histórico junto'],['Decide a próxima'])]
for i,(t,a,b) in enumerate(E):
    bg=FLO if i%2==0 else GRAF; im=f(bg); d=ImageDraw.Draw(im); d.text((W+30,-70),str(i+1),font=font(560,700),fill=(50,80,66) if i%2==0 else (32,36,46),anchor='ra'); pag(d,i+2,N); d.text((80,200),f'Etapa {i+1} de 5',font=font(36,600),fill=LIM,anchor='lm'); d.text((80,300),t,font=font(112,600),fill=BR,anchor='lm')
    y=430; ha=160+98*len(a); d.rounded_rectangle((60,y,W-60,y+ha),40,fill=SUP); d.text((112,y+72),'A Licit',font=font(48,600),fill=FLO,anchor='lm')
    for j,l in enumerate(a): yy=y+165+j*98; d.ellipse((112,yy-24,160,yy+24),fill=FLO); d.line([(123,yy+1),(133,yy+11),(149,yy-9)],fill=LIM,width=7,joint='curve'); d.text((190,yy),l,font=font(47,500),fill=GRAF,anchor='lm')
    y+=ha+40; hb=160+98*len(b); d.rounded_rectangle((60,y,W-60,y+hb),40,fill=LIM); d.text((112,y+72),'Você',font=font(48,600),fill=GRAF,anchor='lm')
    for j,l in enumerate(b): yy=y+165+j*98; d.ellipse((112,yy-24,160,yy+24),fill=GRAF); d.polygon([(129,yy-12),(129,yy+12),(149,yy)],fill=LIM); d.text((190,yy),l,font=font(50,600),fill=GRAF,anchor='lm')
    im.save(f'out/{o}-{i+2:02d}.png')
im=f(GRAF); y,d=tit(im,7,N,'O que a Licit não faz','Pra ficar claro',GRAF)
for i,(a,b) in enumerate((('Não dá lance por você','O preço é decisão sua.'),('Não assina nem envia','Você revisa e manda no portal.'),('Não promete vitória','Ninguém pode prometer isso.'))):
    y0=440+i*260; d.rounded_rectangle((60,y0,W-60,y0+234),36,fill=(34,39,50)); cx,cy=164,y0+117; d.ellipse((cx-54,cy-54,cx+54,cy+54),fill=(226,72,60)); [d.line((cx-21,cy-21*s,cx+21,cy+21*s),fill=BR,width=13) for s in (1,-1)]; d.text((262,y0+84),a,font=font(52,600),fill=BR,anchor='lm'); d.text((262,y0+158),b,font=font(42),fill=LIM,anchor='lm')
im.save(f'out/{o}-07.png')
def d2(im,d,y):
    for i,(a,b) in enumerate((('A Licit','organiza, mostra e avisa'),('Você','confere, calcula e decide'))): y0=y+i*170; d.rounded_rectangle((60,y0,W-60,y0+150),40,fill=SUP if i==0 else FLO); d.text((112,y0+75),a,font=font(48,600),fill=GRAF if i==0 else LIM,anchor='lm'); d.text((W-112,y0+75),b,font=font(42),fill=GRAF if i==0 else BR,anchor='rm')
fecho(8,N,('Menos procurar.','Mais decidir.'),'Veja as licitações abertas pra sua empresa.',o,d2)
for o in ('edital','quem'):
    s=Image.new('RGB',(4*480,2*600))
    for i in range(8): s.paste(Image.open(f'out/{o}-{i+1:02d}.png').resize((474,593)),(i%4*480,i//4*600))
    s.save(f'/tmp/claude-0/s/124912566018/scratchpad/q/c_{o}.png')
