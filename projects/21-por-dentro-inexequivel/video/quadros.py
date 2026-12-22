# Quadros iniciais dos planos (gpt-image-2), com as fichas do elenco como referencia.
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
E=(" Single vertical film frame, NOT a character sheet, same characters exactly as in the reference sheets. Premium stylized 3D animated feature film look, expressive faces, tactile materials, cinematic lighting with motivated direction, contact shadows, shallow depth of field, neutral white balance, palette of deep forest green #243D32, near-black #101218, off-white and lime green #A8F27A as single accent, no yellow tint. "
 "The main action sits in the middle of the frame; the bottom quarter is simple and uncluttered. Absolutely no readable text, letters, numbers or logos anywhere.")
D,N,V='dono','norma','rival'
Q={
'a1':([D],"Low camera, medium close-up: the workshop owner in the apron celebrating with both fists raised and a huge open smile under a bright spotlight, standing on a round platform in a dark auction arena, lime confetti falling."),
'a2':([D],"A bright public school classroom in the morning, daylight from big windows. A group of cute cartoon primary-school children in white and green uniforms sit on the floor writing on their notebooks on their laps, because the room has no desks at all. The big empty floor is evident. No adults in frame."),
'a3':([D],"In his carpentry workshop, morning light through a high window with floating sawdust: the owner beside a finished wooden school desk, one hand proudly on its top, tall stacks of identical school desks behind him."),
'b1':([D,V],"Wide symmetrical shot in a dark auction arena: two tall round pillars side by side at exactly the same height, like elevator platforms. On the left one stands the workshop owner in the apron behind a small console with a big lime button; on the right one stands the thin rival in gray suit behind an identical console. They stare at each other. Spotlights from above."),
'b2':([V],"Tight close-up of the thin rival in gray suit leaning over a console, one long finger hovering over a big glowing lime button, sly side glance to the left."),
'b3':([D],"Tight close-up of the workshop owner in the apron, sweat drops on the forehead, teeth clenched, competitive glare to the right, his fist raised above a big glowing lime button."),
'c1':([D],"High angle shot from above: the workshop owner in the apron on a round pillar platform high above a deep dark shaft, both fists raised together over his head about to smash a big glowing lime button on the console."),
'd1':([D],"Dramatic low view at the bottom of a deep dark round shaft: the small workshop owner in the apron stands alone at the bottom looking up, worried; high above him a horizontal thin glowing lime ring of light runs around the wall of the shaft. A cold beam of light falls on him."),
'e1':([N,D],"Over the shoulder of the workshop owner in the apron (his back and curly hair out of focus in the foreground left): the auction official with glasses and green cardigan sits at a desk, looking at a single sheet of paper through a big magnifying glass that enlarges one of her eyes, one eyebrow raised, suspicious."),
'f1':([D],"Medium close-up of the workshop owner in the apron in front of a desk, giving two thumbs up with an exaggerated charming salesman smile and raised eyebrows, office behind him softly blurred."),
'g1':([],"Detail shot in a carpentry workshop, NO PEOPLE, no characters, empty workshop, low camera: a heavy stack of raw timber planks held by ropes in the air, about 40 centimeters above the wooden workbench, sawdust on the bench, daylight from the side."),
'g2':([],"Detail shot, low camera: the hands of two carpenters in green work gloves, one with a hand plane on a wooden desk top making long curly wood shavings, the other holding the desk top. Side daylight."),
'g3':([],"Detail shot, NO PEOPLE, no characters, low camera at road level: a small off-white and forest green delivery truck loaded with stacked wooden school desks parked on a street, front of the truck to the left, side view, morning light."),
'g4':([],"Detail shot, low camera: a stack of plain white documents on an office desk, and only the hand and forearm of an office clerk in a plain off-white shirt sleeve holding a wooden rubber stamp above it, about to stamp. No face, no body visible. Bright green office wall behind, blurred."),
'h1':([D],"The workshop owner in the apron stands beside a tall unstable tower, taller than him, made of timber planks, a toolbox, a small truck model and piles of plain papers stacked on top of each other, leaning toward him; he looks up at it with wide scared eyes, hands open to hold it. Dark arena, spotlight."),
'i1':([D],"Inside a warehouse: the workshop owner in the apron has just opened a big sliding door, daylight streaming in behind him with volumetric rays and dust, and in front of him tall neat stacks of timber fill the warehouse. He looks at them with a hopeful surprised smile."),
'i2':([N,D],"At the auction official's desk, side view: the workshop owner in the apron, calm and confident, holds out a thick forest green folder to the auction official with glasses and green cardigan, who reaches for it, slightly impressed."),
'j1':([D],"A construction site at a bright morning: a concrete building skeleton with scaffolding, a crane holding a long horizontal glowing lime beam at mid height. In the foreground the workshop owner wearing a white hard hat and his green apron looks up at it, seen from three quarter back."),
'k2':([D],"Close shot at his workbench in the evening, one white desk lamp: the workshop owner in the apron, pencil in hand, concentrated, doing math on a blank notebook, a small pocket calculator with a blank screen beside it, a folded paper and a sample of wood near his hand."),
'k1':([D],"Low camera at floor level: the workshop owner in the apron kneels and paints a straight thick lime green line on a dark concrete floor with a paint roller, focused, the wet paint shines, the line runs toward the camera."),
'l1':([D,V],"Wide shot in a dark auction arena: two round pillars side by side. On the left pillar the workshop owner in the apron stands calm with arms crossed, a glowing lime ring lit around the top of his pillar. On the right pillar, already a little lower, the thin rival in gray suit frantically presses the button of his console, manic smile."),
'l2':([N],"Medium shot, camera frontal: the auction official with glasses and green cardigan stands behind her desk, looks straight at the camera with a restrained satisfied smile, a green folder under her arm, one hand open and low. Dark green office, soft white key light."),
'l3':([D],"Medium close-up: the workshop owner in the apron in his bright workshop, relieved and proud, small genuine smile, hugging a thick forest green folder against his chest, desks being loaded on a truck behind him, blurred."),
}
def f(k):
    o=f'q/{k}.png'
    if os.path.exists(o): return k,'ok'
    r,p=Q[k]; c=['python3','../../../scripts/gera_imagem.py','openai',p+E,o,'--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium']
    for x in r or []: c+=['--ref',f'q/{x}.png']
    return k,subprocess.run(c,capture_output=True,text=True).stdout.strip()[-90:]
if __name__=='__main__':
    with ThreadPoolExecutor(8) as e:
        for r in e.map(f,sys.argv[1:] or Q): print(*r,flush=True)
