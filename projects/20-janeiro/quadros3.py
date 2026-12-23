# Quadros iniciais da quinzena 2: 20/01 e 27/01 (Dona Norma), 22/01 (socios), 29/01 (Lu e Nando).
import quadros as Q0,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
RL=Q0.REAL; VE=Q0.D+'norma_vespera.png'; EX=Q0.D+'norma_expediente.png'; EM=Q0.D+'empresarios.png'; AD='../10-ads-dezembro/'
V="Same woman, same clothes and glasses, same office as in Attachment 1, early morning on a grey rainy day: cool dim window light, the room lights still off, soft light from a computer monitor on her face. Her face is clearly visible and well exposed, the background darker. The only vivid lime green object is one closed folder. "
SC="Same woman, same face, hair, cardigan and blouse as in Attachment 1. PLACE: the inner courtyard of a small Brazilian public school that has just been renovated, empty: freshly painted off-white and pale green walls, a covered walkway with simple columns, new concrete floor, blue classroom doors, a tree, open bright midday daylight with neutral white balance. NO children, no other people. She carries one vivid lime green folder, the only lime object. "
SO="Attachment 1 shows Rafael (31, short dark curly hair, short beard, round thin black glasses, charcoal sweatshirt), Attachment 2 shows Jorge (62, dark brown skin, short grey hair, thick grey moustache, light-blue short-sleeved shirt). Keep EXACTLY the same two men and faces, no hard hats. PLACE: end of a cloudy work day beside a small building site, they sit on the open tailgate of an old white pickup truck with tools, a level and a bag of cement in the bed, brick wall and scaffolding blurred behind, cool soft neutral daylight. The only vivid lime green object is a small thermos bottle. "
S2="Same two men, same clothes, same pickup tailgate, same place and cool soft light as in Attachment 1. "
LU="Same two people, same faces and same clothes as in Attachment 1. PLACE: now INSIDE her small furniture workshop in the morning: workbench with an old closed desktop computer and messy stacks of paper and cardboard folders, wood planks, clamps, sawdust, large window with cool clean daylight. The only vivid lime green object is one plastic folder. "
L2="Same two people, same clothes, same workshop and same cool clean light as in Attachment 1. "
Q={
'norma07/a':(V+"Medium shot: she sits at the desk, the monitor seen from behind at the edge of the frame, both hands open on the desk, looking up from the monitor to the camera, tired and disappointed, mouth closed."+RL,[VE]),
'norma07/b':(V+"New camera position: tight three-quarter close-up of her face, looking at the camera, sober and a little sad, mouth closed, rain drops on the window blurred behind."+RL,[VE]),
'norma07/c':(V+"New camera position: she stands by the rainy window, waist-up, arms crossed over the closed lime green folder, looking at the camera, one eyebrow raised, dry humour."+RL,[VE]),
'norma07/d':(V+"She is standing at the desk putting on a dark raincoat over her cardigan, one hand on the closed lime green folder on the desk, small hopeful smile at the camera, mouth closed. Medium shot, slightly low angle."+RL,[VE]),
'norma08/a':(SC+"Medium shot, slightly low handheld angle: she has just walked in, folder under her arm, looks around and then at the camera, quietly proud, mouth closed."+RL,[EX]),
'norma08/b':(SC+"Tight three-quarter close-up under the covered walkway, looking at the camera, warm and serious, mouth closed."+RL,[EX]),
'norma08/c':(SC+"Waist-up beside a blue classroom door, one open hand resting on the freshly painted wall, looking at the camera with a dry amused half smile, mouth closed."+RL,[EX]),
'norma08/d':(SC+"She sits on a simple concrete bench under the tree, folder on her lap, relaxed, smiling discreetly at the camera, the whole renovated school front behind her. Medium-wide shot."+RL,[EX]),
'emp03/a':(SO+"Medium two-shot from the front: Jorge on the left looks ahead, serious, holding a small coffee cup; Rafael on the right turns to him, curious. Both mouths closed."+RL,[AD+'rafael/rafael_master.png',AD+'jorge/jorge_master.png']),
'emp03/b':(S2+"Over Rafael's shoulder: Jorge in focus, medium close-up, heavy thoughtful look, coffee cup in hand, mouth closed. Rafael's shoulder and hair blurred in the foreground."+RL,['emp03/a.png']),
'emp03/c':(S2+"Reverse angle over Jorge's shoulder: Rafael in focus, medium close-up, leaning forward, eyebrows raised, attentive, mouth closed. Jorge's shoulder and grey hair blurred in the foreground."+RL,['emp03/a.png']),
'emp04/a':(LU+"Medium two-shot from the front of the workbench: she stands with both hands on the messy pile of papers, exasperated and amused; he stands beside her with a small coffee cup, listening. Both mouths closed."+RL,[EM]),
'emp04/b':(L2+"Over his shoulder: the woman in focus, medium close-up, one hand on her hip, about to laugh at herself, looking at him, mouth closed. His dark green shoulder blurred in the foreground."+RL,['emp04/a.png']),
'emp04/c':(L2+"Reverse angle over her shoulder: the man in focus, medium close-up, leaning on the workbench, amused curious look at her, mouth closed. Her navy shoulder and dark bun blurred in the foreground."+RL,['emp04/a.png']),
}
def f(k):
    if os.path.exists(k+'.png'): return k,'existe'
    c=['python3','../../scripts/gera_imagem.py','openai',Q[k][0],k+'.png','--tamanho','1024x1536','--modelo','gpt-image-2','--qualidade','high']
    for r in Q[k][1]: c+=['--ref',r]
    z=subprocess.run(c,capture_output=True,text=True,timeout=560); return k,(z.stdout+z.stderr).strip()[-110:]
if __name__=='__main__':
    ks=sys.argv[1:] or list(Q); A=[k for k in ks if k not in('emp03/b','emp03/c','emp04/b','emp04/c')]; B=[k for k in ks if k not in A]
    for g in(A,B):
        with ThreadPoolExecutor(6) as e:
            for r in e.map(f,g): print(r,flush=True)
    from PIL import Image
    im=Image.new('RGB',(7*300,2*450))
    for i,k in enumerate(Q):
        if os.path.exists(k+'.png'): im.paste(Image.open(k+'.png').convert('RGB').resize((300,450)),(i%7*300,i//7*450))
    im.save('/tmp/claude-0/s/124912566018/scratchpad/q/q2.jpg',quality=88)
