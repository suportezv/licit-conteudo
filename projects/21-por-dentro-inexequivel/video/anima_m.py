# Clipes mudos do #8 em bonecos de madeira: so os planos em que a atuacao importa. O resto e quadro parado com camera (MV do monta.py).
import sys,os; sys.path.insert(0,'/home/user/licit-conteudo/projects/10-ads-dezembro/storyboard-r1'); import gera_omni as G
from concurrent.futures import ThreadPoolExecutor
BASE=("Animate this image as the first frame of a handmade stop-motion film with carved, painted WOODEN puppets. Keep the wooden figures, visible wood grain, tiny painted dot eyes, carved hair, set, colors and light exactly as in the image during the whole shot; rigid wooden heads and bodies that turn only at the joints; never turn into real people, never smooth plastic, never glossy eyes. Slight stop-motion cadence, clear acting, comic timing. "
 "The action starts immediately in the first instant. Nobody speaks, mouths make no speech. Audio: only soft ambient sound, no music, no voices. No text or subtitles appear. ")
C={
'a1':(5,"He shakes his raised fists in triumph twice. After about two seconds he looks at the laptop screen, freezes, and his arms come down slowly while his smile turns into confused disappointment. Slow push-in to his face."),
'b1':(4,"The man on the left climbs down one rung of his ladder with a small hop, then the man on the right climbs down one rung lower, then the left one goes down one more, then the right one again, glaring at each other. Static wide camera."),
'e1':(5,"She moves the magnifying glass slowly along the paper, stops, lowers the paper a little and raises one eyebrow looking straight at the man in front of her. The man's shoulders tense up."),
'f1':(4,"He shakes his two thumbs up with a charming nod; after one and a half seconds a blank white sheet of paper flies in from the front and slaps flat onto his face, covering it, and he freezes with the thumbs still up."),
'h1':(4,"The tower sways, he tries to hold it with both hands, and it collapses over him in a big tumble of planks and papers; at the end only one arm sticks out of the pile and loose papers float down."),
'i2':(4,"She takes the folder, opens it, runs one finger down a page, raises both eyebrows and nods approvingly at him. He exhales, relieved."),
'l1':(6,"The man on the left stays completely still on the ground, arms crossed, calm. The man in the suit keeps tapping his cellphone and climbing down inside the hole, step by step, lower and lower, until he disappears below the ground. Then the man on the left glances down at the hole and shrugs."),
}
def roda(C,ks,base=BASE):
    G.BASE=base; G.C=C; G.IMG.clear(); G.IMG.update({k:'q/'+k for k in C}); os.makedirs('omni',exist_ok=True); tot=0
    with ThreadPoolExecutor(3) as e:
        for r in e.map(G.gera,ks or C): print(*r,flush=True); tot+=r[2]
    print('tokens',tot,'US$ %.2f'%(tot*12/1e6))
    for k in ks or C:   # quadros para o monta
        if os.path.exists(f'omni/{k}.mp4'): os.makedirs(f'tmp/f/{k}',exist_ok=True); os.system(f"ffmpeg -nostdin -v error -y -i omni/{k}.mp4 -vf fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920 -q:v 2 tmp/f/{k}/%04d.jpg")
if __name__=='__main__': os.chdir(os.path.dirname(os.path.abspath(__file__))); print('segundos',sum(c[0] for c in C.values())); roda(C,sys.argv[1:])
