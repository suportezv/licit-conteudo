# Por Dentro em BONECOS DE MADEIRA (aprovado pelo usuario em 22/dez/2026). Receita da serie: S (estilo), E (fecho), FICHAS.
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
V8=os.path.dirname(os.path.abspath(__file__))+'/'; B=V8+'../estilos2/'
S=("STYLE: handmade painted WOODEN figures photographed as a stop-motion miniature film: bodies and heads carved from simple squared wood pieces with softened edges, visible subtle wood grain under matte paint, hair and moustache as one carved painted piece, tiny painted dot eyes, painted eyebrows and mouth, simple jointed arms and simple carved hands. Adult proportions, head only slightly larger than normal. Sets are handcrafted miniatures of wood, cardboard and fabric. Tactile, warm, artisanal, humorous but grown-up. Exactly the same figure style, materials and lighting as Attachment 1. "
 "SETTING is ordinary, recognizable small-town Brazil. It must NOT look like a videogame, no voxels, no pixels, no neon, no glow, no sci-fi, no stage, no arena; NOT a Pixar or Disney look, no big glossy eyes, no realistic human skin. ")
E=(" Single vertical film frame. Natural daylight, neutral white balance, natural wood browns, never orange or yellow cast. Colors: natural wood, off-white, forest green #243D32, gray; vivid light green #A8F27A only on the one object described as light green. Clear silhouettes, exaggerated readable expressions, main action in the middle of the frame, bottom quarter simple. Anatomy correct: two arms, two hands per person. Absolutely no readable text, letters, numbers or logos.")
O="the carpentry owner (thick dark moustache, dark hair graying at the sides, off-white shirt, forest green apron, pencil behind the ear)"; NO="the procurement official (woman about 55, gray bun, black glasses, dark green cardigan)"; RV="the rival (thin man about 40, slicked back black hair, clean shaven, light gray suit, dark green tie)"
FICHAS={
'dono':([B+'B1.png',B+'B3.png'],"Character sheet on a plain light gray background of "+O+", identical to the man in the attachments: full body front, three quarter and side views, plus four head close-ups: joy, panic, competitive glare, relief."),
'norma':([B+'B2.png'],"Character sheet on a plain light gray background of "+NO+", identical to the woman in Attachment 1: full body front, three quarter and side views, plus four head close-ups: suspicious with one eyebrow raised, serious, surprised, restrained smile."),
'rival':([B+'B1.png'],"Character sheet on a plain light gray background of a NEW character in the same wooden figure style, "+RV+", tall and thin: full body front, three quarter and side views, plus four head close-ups: smug, sly side glance, manic smile, shock. The man in the attachment must not appear."),
}
D,N,V='dono','norma','rival'; YARD="the open yard of the carpentry workshop, painted wall with darker green lower half, stacked planks, sunny day"
Q={
'a2':([],"a bright simple Brazilian public school classroom in the morning. Six wooden figure CHILDREN about 8 years old, girls and boys, varied hair and skin tones, white and green uniforms, no facial hair, sit on the floor writing on notebooks on their laps because the room has NO desks and NO tables at all. The big empty tiled floor is evident. No adults."),
'a3':([D],"in his workshop, "+O+" stands beside one finished wooden school desk, one hand proudly on its top, tall stacks of identical school desks behind him."),
'b1':([D,V],"wide symmetrical shot in "+YARD+": two tall wooden painter's stepladders of exactly the same height, side by side. On top of the left one stands "+O+", on top of the right one stands "+RV+", each holding a cellphone in one hand, glaring at each other like in a duel. Whole ladders visible down to the ground."),
'b2':([V],"tight close-up of "+RV+" on top of a stepladder, tapping his cellphone with one finger, sly side glance to the left, smug smile. Yard softly blurred."),
'b3':([D],"tight close-up of "+O+" on top of a stepladder, teeth clenched, competitive glare to the right, finger raised high about to tap his cellphone hard. Yard softly blurred."),
'c1':([D],"high angle from above in "+YARD+": "+O+" has climbed down his long wooden ladder into a square hole dug in the dirt ground, only from the waist up out of the hole, one arm raised in triumph with the cellphone, huge smile, not noticing he is already below ground level."),
'd1':([D],"at the bottom of a deep square hole dug in brown earth, seen from inside: "+O+" stands small beside the foot of the ladder looking up, worried; high above him a straight horizontal light green painted stripe runs across the earth wall; blue sky in the square opening at the top."),
'e1':([N,D],"small city hall office with paper folders and a metal cabinet: over the shoulder of "+O+" (back of head out of focus at left foreground), "+NO+" sits at her desk looking at a single blank sheet of paper through a magnifying glass, one eyebrow raised, suspicious."),
'f1':([D],"medium close-up at the counter of a small city hall office: "+O+" gives two thumbs up with an exaggerated charming salesman smile and raised eyebrows, office softly blurred behind."),
'g1':([],"detail shot in the carpentry workshop, NO people: a heavy stack of raw timber planks held by ropes hangs about 30 centimeters above the wooden workbench, sawdust on the bench."),
'g2':([D],"detail shot, low camera: only the two carved wooden hands and rolled off-white sleeves of the carpenter pushing a hand plane on a desk top, long curly wood shavings. No face."),
'g3':([],"detail shot, NO people, low camera at street level: an old white Brazilian delivery truck loaded with stacked wooden school desks parked on a cobblestone street with simple houses, side view, front of the truck to the left."),
'g4':([],"detail shot, low camera: a pile of plain blank papers on an office desk, and only the carved wooden hand and forearm of a clerk in an off-white sleeve holding a wooden rubber stamp just above it. No face."),
'i1':([D],"inside a simple storage shed: "+O+" has just slid open a big door, daylight streams in behind him, and in front of him tall neat stacks of timber fill the shed. Hopeful surprised smile."),
'i2':([N,D],"at the counter of the small city hall office, side view: "+O+", calm and confident, hands a thick light green folder to "+NO+", who reaches for it, slightly impressed, both eyebrows raised."),
'j1':([D],"a small construction site on a sunny morning: unfinished brick and concrete building with wooden scaffolding, a simple crane lifting a long horizontal beam painted light green. In the foreground "+O+", now wearing a white hard hat, looks up at it, seen from three quarter back."),
'k2':([D],"close shot at his workbench: "+O+", pencil in hand, concentrated, doing math on a blank notebook, a small pocket calculator with blank screen, a coffee glass and a wood sample near his hand."),
'k1':([D],"low camera at floor level in the workshop: "+O+" kneels and paints a straight thick light green line on the gray cement floor with a paint roller, focused, the line runs toward the camera."),
'l1':([D,V],"wide shot in "+YARD+": on the left "+O+" stands calmly on the solid ground with arms crossed at the foot of his stepladder, feet right on a WIDE vivid light green painted line that crosses the ground. On the right "+RV+" keeps climbing down his ladder into a square hole in the dirt, only his chest, head and one arm with cellphone visible above the ground, manic smile."),
'l2':([N],"medium shot, frontal: "+NO+" stands behind the counter of the small city hall office, looks straight at the camera with a restrained satisfied smile, one open hand raised inviting someone to come forward."),
'l3':([D],"medium close-up: "+O+" in his bright workshop, relieved and proud, small genuine smile, hugging a thick light green folder against his chest, a truck with desks blurred behind him."),
}
def gera(o,refs,p,est=B+'B1.png'):
    if os.path.exists(o): return o,'ja existe'
    c=['python3',V8+'../../../scripts/gera_imagem.py','openai',S+'SCENE: '+p+E,o,'--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium']
    for x in ([est] if est not in refs else [])+refs: c+=['--ref',x]
    z=subprocess.run(c,capture_output=True,text=True); return o,(z.stdout+z.stderr).strip()[-70:]
def lote(Q,ks=None,fic=V8+'q/',n=8):
    with ThreadPoolExecutor(n) as e:
        for r in e.map(lambda k:gera(f'q/{k}.png',[fic+x+'.png' if '/' not in x else x for x in Q[k][0]],Q[k][1]),ks or Q): print(*r,flush=True)
def folha(ks,o='q/folha.jpg',nc=6):
    from PIL import Image
    ks=[k for k in ks if os.path.exists(f'q/{k}.png')]; im=Image.new('RGB',(nc*330,-(-len(ks)//nc)*495))
    for i,k in enumerate(ks): im.paste(Image.open(f'q/{k}.png').convert('RGB').resize((328,493)),(i%nc*330,i//nc*495))
    im.save(o,quality=88)
if __name__=='__main__':
    os.chdir(V8)
    if sys.argv[1:]==['fichas']: lote(FICHAS); folha(FICHAS,'q/fichas.jpg',3)
    else: lote(Q,sys.argv[1:]); folha(['a1']+list(Q)[:-5]+['h1']+list(Q)[-5:])
