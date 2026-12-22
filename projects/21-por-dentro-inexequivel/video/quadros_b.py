# Quadros do #8 em blocos de cinema (22/dez, escolha do usuario: "cuidado para nao ficar muito realista e perder o lado ludico").
# Reaproveita as cenas de quadros.py e troca so a linguagem.
import subprocess,sys,os,re
from concurrent.futures import ThreadPoolExecutor
import quadros as A
S=("STYLE: playful block-built world, like a charming premium block animation. Every person and object is built from BIG clean chunky cubes: perfectly cubic heads with flat front faces, box torso, box arms and legs, mitten block hands with no separate fingers. Faces are super simple and very expressive: large square flat eyes, thick block eyebrows, simple block mouth, all as flat shapes on the cube face. Smooth matte solid-color blocks with soft beveled edges, NO skin texture, NO wrinkles, NO realistic fabric, NO grime. Exaggerated funny poses, clear silhouettes, comic timing. "
 "Cinematic but cheerful: soft global illumination, clear readable bright key light, colored rim light, gentle depth of field, simplified uncluttered set of large blocks. Not photorealistic, not dark and gritty, not a videogame screenshot, no game interface, original design. ")
E=(" Single vertical film frame, NOT a character sheet; characters exactly as in the reference sheets. Palette: forest green #243D32 and lighter greens, near-black #101218, off-white, light gray, natural wood, lime green #A8F27A as the bright accent. Neutral white balance, no yellow or orange cast, skin tones natural brown as in the reference sheets, never orange. Main action in the middle of the frame, bottom quarter simple. Absolutely no readable text, letters, numbers or logos.")
F={'dono':"Character sheet on plain light gray background: a Brazilian carpentry workshop owner about 50, natural medium brown block skin (#A9714B, desaturated, NOT orange), black block curly hair with gray sides, big black block moustache, off-white shirt with rolled sleeves, forest green work apron, a lime pencil in the apron pocket. Full body front, three quarter and side views, plus four head close-ups: joy, panic, competitive glare, relief.",
'norma':"Character sheet on plain light gray background: a Brazilian government procurement official, woman about 55, natural brown block skin (#B5805C, desaturated, NOT orange), gray hair made of cubes in a high cube bun with a dark blue pen through it, square black glasses, forest green block cardigan over off-white blouse. Full body front, three quarter and side views, plus four head close-ups: suspicious with one eyebrow raised, serious, surprised, restrained smile.",
'rival':"Character sheet on plain light gray background: a rival businessman about 40, tall and very thin block body, pale block skin, slicked back black block hair, thin block moustache absent, light gray block suit, white shirt, dark green tie. Full body front, three quarter and side views, plus four head close-ups: smug, sly side glance, manic smile, shock."}
def limpa(p):
    for a,b in((r'curly wood shavings','block wood shavings'),(r'cute cartoon ','block '),(r'one long finger','one block hand'),(r'sweat drops','big cube sweat drops'),(r'that enlarges one of her eyes','that comically enlarges one of her square eyes')): p=re.sub(a,b,p)
    return p
EX={'a2':' All of them are CHILDREN about 8 years old, girls and boys, varied hair and skin tones, small bodies, completely clean faces, no facial hair, no apron.','b1':' The two pillars are very tall, rising from darkness, seen from top to far below. No audience, no other people.','l1':' No audience, no other people.','c1':' No audience.'}
def f(k):
    o=f'q/{k}.png'
    if os.path.exists(o): return k,'ok'
    if k in F: r,p=[],S+F[k]+' No text or labels.'
    else: r,p=A.Q[k]; r=[] if k=='a2' else r; p=S+'SCENE: '+limpa(p)+EX.get(k,'')+E
    c=['python3','../../../scripts/gera_imagem.py','openai',p,o,'--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium']
    for x in r or []: c+=['--ref',f'q/{x}.png']
    z=subprocess.run(c,capture_output=True,text=True); return k,(z.stdout+z.stderr).strip()[-90:]
if __name__=='__main__':
    with ThreadPoolExecutor(8) as e:
        for r in e.map(f,sys.argv[1:] or A.Q): print(*r,flush=True)
