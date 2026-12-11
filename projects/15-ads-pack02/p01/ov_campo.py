import sys; sys.path.insert(0,'..')
from estatico import *
im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
x0,y0,x1,y1=90,1150,990,1290
sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+14,x1,y1+14),30,fill=(0,0,0,120)); sh=sh.filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(sh)
d.rounded_rectangle((x0,y0,x1,y1),30,fill=BR)
d.text((x0+44,(y0+y1)//2),'CNPJ da sua empresa',font=font(40),fill=AP,anchor='lm')
d.rounded_rectangle((x1-300,y0+18,x1-18,y1-18),22,fill=LIM)
d.text((x1-159,(y0+y1)//2),'Ver grátis',font=font(40,600),fill=GRAF,anchor='mm')
im.save('ov/campo.png')
