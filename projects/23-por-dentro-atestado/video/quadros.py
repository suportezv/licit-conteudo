# Quadros do #9 em blocos de cinema: estilo e fichas do #8 (21-por-dentro-inexequivel/video/quadros_b.py).
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
P8='/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video/'
exec(open(P8+'quadros_b.py').read().split("F={'dono'")[0].replace('import quadros as A',''))
D,N=P8+'q/dono.png',P8+'q/norma.png'; O="the workshop owner in the green apron (Attachment 1)"; PG="the procurement official with the gray cube bun and green cardigan"
Q={
'a1':([D],"a GIANT closed off-white block door with a huge keyhole, twenty times taller than "+O+", who stands at its foot seen from the front three quarter, hands on hips, looking up amazed. Next to him a small glass window in the wall shows a big lime green key resting on a pedestal INSIDE, on the other side. Wide low angle, bright."),
'a2':([D],"close-up of "+O+" with his block face pressed flat against a window glass, squashed funny expression, eyes looking down at a glowing lime green key on a pedestal on the near side of the glass. Camera is inside the room."),
'b1':([D],"a happy block client, a woman with curly brown block hair and a yellow-free white blouse, hands a blank sheet of paper with a round lime seal to "+O+" across a brand new block wooden table he just delivered. Both beaming. Medium two-shot, sunny room."),
'c1':([D],"at his desk in the workshop, "+O+" pins a huge round lime medal made of blocks on his own chest with a very proud face and closed eyes, a blank sheet and a giant pencil in front of him. Comic."),
'c2':([N],PG+" (Attachment 1) holds a blank sheet of paper by one corner, away from her body, looking straight at the camera with one eyebrow very high, totally unimpressed. Medium close-up, clean office."),
'd1':([D],"on the hood of a small old white block car, a chubby block man with black square sunglasses, open floral dark green shirt and a cheeky grin signs a blank sheet with a pen, while "+O+" looks nervously over his shoulder to both sides like a lookout. Medium shot, street with block trees."),
'd2':([N,D],PG+" (Attachment 1) stretches an open empty palm toward the camera side, waiting, serious; in front of her counter the workshop owner in green apron (Attachment 2) and a chubby block man with black square sunglasses and floral dark green shirt freeze stiff with wide eyes and big cube sweat drops, pockets turned inside out. Medium three-shot."),
'd3':([D],O+" sits on a little stool OUTSIDE a tall closed dark green block gate, chin on hands, bored, now with a very long gray block beard reaching the floor and a block cobweb between him and the gate, a small block bird on his head. Comic wide shot, day."),
'e1':([D],"a bright private school classroom with neat rows of about thirty new wooden block student tables with lime green edges; "+O+" stands in front with open arms, remembering, big happy surprised smile. Wide shot. No children."),
'e2':([D],"a school principal, a dark-skinned block woman with short black block hair, round-square glasses and white blazer, stamps a blank sheet with a lime stamp on her desk; "+O+" leans over the desk watching, delighted. Medium two-shot."),
'f1':([D],"close-up from above of a workbench: two square block hands (brown, no fingers) put a blank sheet with a round lime seal and a small blank white receipt slip together inside an open lime green folder. Wood shavings as blocks around."),
'g1':([D],"an enormous tower of two hundred stacked wooden block tables reaching up to the sky; at its foot tiny "+O+" holds up one small sheet of paper and leans back looking up, mouth open. Extreme low angle, bright sky."),
'g2':([D],"in a clean studio-like set, a vertical wall gauge with a glowing lime horizontal beam high above; "+O+" stands on tiptoe on ONE low wooden block step, stretching one arm up and falling far short of the beam. Full body, side three quarter."),
'h1':([D],"a cozy small restaurant with new wooden block tables; a block chef with tall white hat gives a blank sheet with a round lime seal to "+O+", both smiling. Medium two-shot."),
'h2':([D],"a small modern office with new wooden block desks; a young block manager with a ponytail and light gray blazer slides a blank sheet with a round lime seal across the desk to "+O+", who grabs it eagerly. Medium two-shot."),
'h3':([D],"same clean studio-like set with a vertical wall gauge and a glowing lime horizontal beam; "+O+" stands on top of THREE stacked wide wooden block steps of different wood tones, his head and raised fists now clearly above the glowing lime beam, celebrating. Full body, side three quarter, small cube confetti."),
'i1':([D],"two block doors side by side in a bright hallway: on the left a huge gray door with a giant padlock; on the right a small modest wooden door, wide open, with soft lime light coming out. "+O+" seen from three quarter back, scratching his head, turns to the small open door with a hopeful smile."),
'j1':([D],"in front of a small white community health post with a plain green block cross, "+O+" carries a new wooden block bench over his shoulder toward a row of nine finished benches, whistling proudly. Wide shot, sunny morning."),
'j2':([D],"at the health post entrance, a block nurse coordinator with light green uniform and black block hair in a bun hands a blank sheet with a big glowing lime round seal to "+O+", who receives it with both hands, eyes shining, moved. Medium two-shot, sunny."),
'k1':([D],"the same GIANT off-white block door now swinging open with a flood of bright daylight and lime glow coming through; tiny "+O+" stands in front holding a big lime green key over his shoulder, seen from behind three quarter. Epic but cheerful wide low angle."),
'l1':([D],"medium close-up of "+O+" walking through a bright open doorway toward the camera, lime green folder under his arm, confident happy grin, one block hand waving. Soft bright background."),
}
def f(k):
    o=f'q/{k}.png'
    if os.path.exists(o): return k,'ok'
    r,p=Q[k]; c=['python3','../../../scripts/gera_imagem.py','openai',S+'SCENE: '+p+E,o,'--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium']
    for x in r: c+=['--ref',x]
    z=subprocess.run(c,capture_output=True,text=True); return k,(z.stdout+z.stderr).strip()[-90:]
if __name__=='__main__':
    with ThreadPoolExecutor(8) as e:
        for r in e.map(f,sys.argv[1:] or Q): print(*r,flush=True)
    from PIL import Image
    im=Image.new('RGB',(7*290,3*435))
    for i,k in enumerate(Q):
        if os.path.exists(f'q/{k}.png'): im.paste(Image.open(f'q/{k}.png').convert('RGB').resize((290,435)),(i%7*290,i//7*435))
    im.save('q/folha.jpg',quality=88)
