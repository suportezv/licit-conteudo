# Poses intermediarias em stop motion: cada pose e uma edicao do quadro base (mesma camera, mesmo cenario).
import os,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
V8=os.path.dirname(os.path.abspath(__file__))+'/'
B=("This is one frame of a stop-motion film with carved painted wooden puppets. Produce the NEXT frame of the SAME shot: identical camera position, framing, lens, set, props, light, colors, puppet design, clothing and materials, every background object in exactly the same pixel position. The camera did not move. Change ONLY this: ")
F=" Everything else stays untouched. No text, letters or logos."
def pose(o,base,p):
    if os.path.exists(o): return o,'ja existe'
    c=['python3',V8+'../../../scripts/gera_imagem.py','openai',B+p+F,o,'--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium','--ref',base]
    z=subprocess.run(c,capture_output=True,text=True); return o,(z.stdout+z.stderr).strip()[-60:]
H="the man with the moustache"
P={   # q/<k>.png e a pose 0; aqui 1, 2, 3...  (ordem de uso no monta.py)
'a2':["the boy in front stops writing, straightens his back and puts one hand on his lower back with an uncomfortable grimace.","the boy in front looks around at the empty floor with a puzzled sad face, both palms up; the girl next to him turns her head and looks at him."],
'a3':[H+" bends slightly over the small table and measures its top with his open hand, one eyebrow raised, thinking.",H+" stands up straight, one hand on his chin, eyes wide and eyebrows high, mouth in a surprised O.",H+" rubs both hands together in front of his chest with a big hopeful grin."],
'b2':["his finger is pressing the cellphone screen, chin down, eyes on the screen, smirking.","he lifts the finger from the screen and looks sideways to the left with one eyebrow very high and a wider, provoking smirk."],
'b3':["the raised finger has come down and is pressing the cellphone screen hard, his shoulders hunched forward, eyes wide on the screen.","the finger lifted a little from the screen, he looks up from the phone toward the right with a triumphant toothy grin and raised eyebrows.","he grips the cellphone with both hands close to his face, frantic, eyes wide open, teeth clenched, two small sweat drops on his forehead."],
'c1':[H+" has the cellphone lowered in front of his chest and presses its screen hard with one finger, teeth clenched, focused.",H+" raises BOTH arms high, eyes closed, laughing with his mouth wide open, cellphone in one hand.",H+" has lowered both arms, resting them on the edge of the hole; his smile has become small and unsure, eyebrows up in the middle, eyes looking sideways."],
'd1':["his face falls: mouth turned down, eyebrows up in the middle, he looks up at the green stripe and lifts one arm pointing at it.","he holds his head with both hands, very worried, mouth open, looking up.","he turns to the camera with an embarrassed face and shrugs, both palms up."],
'f1':["a blank white sheet of paper covers the right half of his face and he is peeling it off with one hand, only one eye visible, embarrassed; the other thumb is still up.","he holds the blank white sheet down at chest height with both hands and looks at the camera with a sheepish guilty face, mouth turned down, eyebrows up in the middle."],
'g1':["the planks have crashed onto the workbench, the ropes hang slack, two planks tilted from the bounce, a burst of sawdust around them.","the stack of planks rests flat and heavy on the workbench, ropes slack on top, a little sawdust settling."],
'g2':["the plane has moved forward to the middle of the board, both hands moved with it, a long curl of wood rising from the plane.","the plane has reached the far end of the board, both hands moved with it, a very long curl of wood hanging, more shavings on the bench."],
'g3':["the truck has driven forward to the left by about a quarter of its own length, a small gray puff of exhaust behind it, the stacked desks tilted slightly back.","the truck has driven forward to the left by about one third of its own length, so its front bumper and headlights are already cut off by the left edge of the frame and more of the street is visible behind it.","the truck has driven forward to the left by about two thirds of its own length, its front already out of the frame, two small puffs of exhaust behind it."],
'g4':["the stamp is pressed down firmly on the top sheet, the hand lower, the pile slightly compressed.","the hand has lifted the stamp high above the pile, and the top sheet now has one round light green stamp mark with no letters."],
'i1':[H+" has turned his head to the timber stacks, eyes wide, mouth open in happy surprise.",H+" now touches the nearest stack of planks with his open hand and looks at it with a big smile.",H+" raises one finger beside his head as if he just had a great idea, delighted, looking at the camera."],
'j1':["the light green beam hangs much LOWER, in front of the first floor of the building, the crane cables longer.","the light green beam hangs much HIGHER, near the top edge of the frame, the crane cables shorter; "+H+" leans his head back looking up.","the light green beam hangs very high near the top edge of the frame, and "+H+" holds his white hard hat with one hand, leaning back, impressed."],
'k2':[H+" types on the small calculator with one finger, looking at it.",H+" looks up and to the side, the pencil touching his chin, thinking, one eyebrow raised.",H+" looks at the notebook with a satisfied small smile, eyebrows up, pencil drawing a firm line on the page."],
'k1':["the green line has just started: only a short piece of wet paint near his knees, the roller close to him.","the roller is much closer to the camera, his arm fully stretched, the green line longer.",H+" lifts the roller from the floor and looks straight at the camera with a firm confident nod and a small smile, the green line complete in front of him."],
'l2':["her raised hand now makes a clear come-here gesture, fingers folded toward her, eyebrows up.","she nods with a slightly bigger closed-mouth smile, the hand open again, inviting."],
}
if __name__=='__main__':
    import time; os.chdir(V8); T=[(f'p/{k}_{i+1}.png',f'q/{k}.png',t) for k,v in P.items() if not sys.argv[1:] or k in sys.argv[1:] for i,t in enumerate(v)]
    with ThreadPoolExecutor(10) as e:
        for r in e.map(lambda a:pose(*a),T): print(*r,flush=True)
    from PIL import Image
    L=[(k,[f'q/{k}.png']+[f'p/{k}_{i+1}.png' for i in range(len(v))]) for k,v in P.items()]; im=Image.new('RGB',(8*240,-(-len(L)//2)*362))
    for j,(k,fs) in enumerate(L):
        for i,f in enumerate(fs):
            if os.path.exists(f): im.paste(Image.open(f).convert('RGB').resize((239,359)),((j%2*4+i)*240,j//2*362))
    im.save('p/folha.jpg',quality=88)
