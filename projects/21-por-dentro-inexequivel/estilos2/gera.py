# 22/dez: usuario achou os blocos "muito geek". Dois graus de reducao, mesmas cenas.
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NO=(" It must NOT look like a videogame: no voxels, no pixel shapes, no cube hair, no cube plants or cube clouds, no neon lines, no glow, no sci-fi, no fantasy architecture. NOT a Pixar or Disney look: no big glossy eyes, no realistic skin, no rounded cartoon realism. Not resembling any existing toy brand. "
 "SETTING: ordinary, recognizable small-town Brazil: a real carpentry workshop with sawdust, tiled floor, painted walls with a darker lower half, plastic chair, coffee thermos, delivery truck, public office counter with paper folders. Natural daylight, neutral white balance, natural browns not orange. Colors: natural wood, off-white, forest green #243D32, gray, and lime green #A8F27A only on ONE small everyday object. "
 "Vertical film frame, bottom quarter simple, no readable text, letters, numbers or logos.")
S={
'A':"STYLE: simple stylized block figures, grown-up and warm: rectangular head and body with generously softened edges, hair and moustache as ONE smooth solid simple shape each, small plain dark oval eyes, simple eyebrows, plain mouth, rounded block hands. Adult proportions (head only a bit larger than normal). Matte painted surfaces. Everyday objects are simplified but recognizable, not made of cubes. Clean commercial 3D illustration, humorous but sober.",
'B':"STYLE: handmade painted WOODEN figures photographed as a stop-motion miniature film: bodies and heads carved from simple squared wood pieces with softened edges, visible subtle wood grain under matte paint, hair and moustache as one carved painted piece, tiny painted dot eyes, painted eyebrows and mouth, simple jointed arms. Adult proportions. Sets are handcrafted miniatures of wood, cardboard and fabric. Tactile, warm, artisanal, humorous but grown-up.",
}
DO="a Brazilian carpentry workshop owner about 50, medium brown, dark hair graying at the sides, thick dark moustache, off-white shirt with rolled sleeves, forest green work apron, pencil behind the ear"
NO_="a Brazilian public procurement official, woman about 55, light brown, gray hair in a bun, black glasses, dark green cardigan over off-white blouse"
Q={
'1':DO+" sits at his plain workbench office table in front of an old laptop, both arms raised celebrating a victory, big happy face; behind him, through the open door, a truck loaded with wooden school tables is leaving. Medium shot.",
'2':"at the counter of a small city hall office, "+NO_+" holds a sheet of paper and looks over her glasses with one eyebrow raised at "+DO+", who smiles nervously and scratches his neck. Medium two-shot from the side of the counter.",
'3':DO+" stands in his workshop yard next to a high stack of planks, paper folders and receipts that leans dangerously, trying to hold it up with both hands, panicked comic face. Full body.",
}
def f(a):
    s,q=a; o=f'{s}{q}.png'
    if os.path.exists(o): return o,'ok'
    c=['python3','../../../scripts/gera_imagem.py','openai',S[s]+NO+' SCENE: '+Q[q],o,'--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium']
    if q!='1': c+=['--ref',f'{s}1.png']; c[3]+=' The workshop owner is the same character, same style as in Attachment 1.'
    pass; z=subprocess.run(c,capture_output=True,text=True); return o,(z.stdout+z.stderr)[-80:].strip()
with ThreadPoolExecutor(4) as e:
    print(*e.map(f,[(s,'1') for s in S])); print(*e.map(f,[(s,q) for s in S for q in '23']))
from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(3*480,2*790),(16,18,24)); d=ImageDraw.Draw(im); F=ImageFont.truetype('../../../assets/fonts/Sora-Variable.ttf',36)
for j,(s,t) in enumerate((('A','A. Blocos suavizados'),('B','B. Bonecos de madeira'))):
    d.text((20,j*790+16),t,font=F,fill=(255,255,255))
    for i,q in enumerate('123'): im.paste(Image.open(f'{s}{q}.png').convert('RGB').resize((476,714)),(i*480+2,j*790+72))
im.save('folha.jpg',quality=90)
