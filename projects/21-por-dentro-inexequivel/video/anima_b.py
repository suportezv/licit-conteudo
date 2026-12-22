# Clipes mudos dos planos (Gemini Omni, imagem para video). Usa o motor do anuncio 1.
import sys,os; sys.path.insert(0,'../../10-ads-dezembro/storyboard-r1'); import gera_omni as G
from concurrent.futures import ThreadPoolExecutor
G.BASE=("Animate this image as the first frame of a premium playful block-world animation. Keep the big clean chunky cubes, flat simple square eyes, thick block eyebrows, characters, set, colors and light exactly as in the image during the whole shot; never turn it realistic, never add skin texture or fingers. Snappy comic timing with anticipation, squash-free rigid blocks rotating at the joints, bouncy secondary motion, very expressive eyebrows and eyes, blinking. "
 "The action starts immediately in the first instant. Nobody speaks, mouths make no speech. Audio: only soft ambient sound, no music, no voices. No text or subtitles appear. ")
C={
'a1':(5,"He pumps his fists in triumph, looking up. After about two seconds the spotlight slides away from him to the right, leaving him in the shadow; his arms drop slowly and his smile falls into confused disappointment as he looks toward where the light went. Slow push-in to his face."),
'a2':(4,"The children write in their notebooks on the floor; the boy in front shifts uncomfortably, rubs his back and looks at the empty floor around him. Gentle dolly forward at floor level."),
'a3':(4,"He slaps the desk top twice proudly, then rubs his hands together and grins with confidence. Slow orbit of the camera to the right."),
'b1':(5,"The left pillar with the workshop owner drops one step down with a jolt, then the right pillar drops lower with a jolt, then the left one drops again even lower, then the right one drops again. Both men wobble at each jolt and press their buttons in turn. Static wide camera."),
'b2':(3,"The businessman presses the green button, the button lights up, and he smiles."),
'b3':(3,"He slams his fist on the glowing button immediately, the button flashes, his eyes widen with competitive excitement."),
'c1':(4,"He presses the green button with both hands. The round elevator platform he stands on goes down smoothly like an elevator, he holds the console and looks around surprised."),
'd1':(5,"He turns around nervously, looks up at the glowing ring far above, tries to jump toward it with one arm stretched and falls short, then swallows hard. Slow tilt up of the camera."),
'e1':(5,"She moves the magnifying glass slowly along the paper, stops, lowers the paper a little and raises one eyebrow looking straight at the man in front of her. The man's shoulders tense up."),
'f1':(4,"He shakes his thumbs up with a charming wink; then a sheet of blank white paper flies in from the front and slaps flat onto his face, covering it, and he freezes with the thumbs still up."),
'g1':(3,"The ropes release instantly and the stack of planks slams down on the workbench with a heavy bounce, throwing up a burst of sawdust."),
'g2':(3,"The plane slides forward along the wood in one strong stroke, a long curly shaving rises from it."),
'g3':(3,"The truck starts immediately and drives off toward the left, the stacked desks bouncing lightly, a small puff of dust."),
'g4':(3,"The hand slams the stamp down on the paper stack immediately, the papers bounce slightly, and it lifts again."),
'h1':(4,"The tower sways, he tries to hold it with both hands, and it collapses over him in a big tumble of planks and papers; at the end only his arm sticks out of the pile and papers float down."),
'i1':(5,"He walks into the warehouse toward the stacks of timber, touches a plank with his hand and his face lights up with a big idea smile. The dust floats in the sun rays. Slow dolly in."),
'i2':(5,"He hands over the folder; she takes it, opens it, runs her finger down a page, raises both eyebrows and nods approvingly at him. He exhales relieved."),
'j1':(5,"The crane lifts the glowing lime beam steadily upward, high above the building skeleton; the man in the hard hat follows it with his head, leaning back and holding his hat. The camera cranes up with it."),
'k2':(4,"He scribbles fast in the notebook, stops, taps the pencil twice on the page, raises his eyebrows as if he found the answer and underlines it with one firm stroke. Slow push-in."),
'k1':(4,"He pushes the paint roller toward the camera, extending the bright wet lime line on the floor, then looks up with a determined nod."),
'l1':(6,"The man on the left stays completely still with arms crossed, calm, and lifts his hands off, his pillar does not move at all. The rival on the right keeps smashing his button and his pillar drops step by step, lower and lower, until he sinks out of sight into the dark below. The man on the left glances down at him and shrugs."),
'l2':(4,"She looks at the camera, raises her open hand and beckons with a clear come-here gesture, with a small satisfied nod."),
'l3':(4,"He lets out a relieved breath, his smile grows, and he raises the folder with a small victorious gesture. Slow push-in."),
}
G.C=C; G.img.__globals__['IMG']={k:'q/'+k for k in C}
if __name__=='__main__':
    import subprocess; os.makedirs('omni',exist_ok=True)
    tot=0
    with ThreadPoolExecutor(3) as e:
        for r in e.map(G.gera,sys.argv[1:] or C): print(*r,flush=True); tot+=r[2]
    print('tokens',tot,'US$ %.2f'%(tot*12/1e6))
