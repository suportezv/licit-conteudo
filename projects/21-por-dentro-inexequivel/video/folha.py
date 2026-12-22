from PIL import Image,ImageDraw
import sys,os; from quadros import Q
im=Image.new('RGB',(11*260,2*395)); d=ImageDraw.Draw(im)
for i,k in enumerate(Q):
    if os.path.exists(f'q/{k}.png'): im.paste(Image.open(f'q/{k}.png').convert('RGB').resize((256,384)),((i%11)*260,(i//11)*395)); d.text(((i%11)*260+5,(i//11)*395+5),k,fill=(255,0,0))
im.save('tmp/folha.png')
