# Telas do Dona Norma #4: cartoes cumulativos no estilo do #3.
from PIL import Image,ImageDraw,ImageFont
F='/home/user/licit-conteudo/assets/fonts/Sora-Variable.ttf'; W,H=1080,1920
GRAF=(16,18,24); LIM=(168,242,122); SUP=(244,246,249); FLO=(36,61,50); AP=(89,97,110)
def font(s,w=500):
    f=ImageFont.truetype(F,s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
C=[('Leia o edital','objeto, itens e exigências antes do "não"','Antes de decidir'),
   ('Documento em dia','certidões válidas na data da sessão','Validade conferida')]
def tela(n,out):
    im=Image.new('RGB',(W,H),GRAF); d=ImageDraw.Draw(im)
    t='O que eu queria que você soubesse'; f=font(46,600); w=d.textlength(t,font=f)
    d.rounded_rectangle((W/2-w/2-40,280,W/2+w/2+40,372),46,fill=LIM); d.text((W/2,326),t,font=f,fill=GRAF,anchor='mm')
    y=470
    for i,(a,b,c) in enumerate(C[:n]):
        d.rounded_rectangle((90,y,W-90,y+260),30,fill=SUP,outline=LIM if i==n-1 else SUP,width=6)
        d.text((140,y+40),f'{i+1}. {a}',font=font(58,600),fill=FLO); d.text((140,y+120),b,font=font(36),fill=AP)
        fc=font(32,600); wc=d.textlength(c,font=fc); d.rounded_rectangle((140,y+180,140+wc+44,y+232),26,fill=FLO); d.text((162,y+206),c,font=fc,fill=(255,255,255),anchor='lm')
        y+=300
    im.save(out)
for n in (1,2): tela(n,f'telas/t_{n}.png')
