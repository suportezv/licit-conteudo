import sys,os; sys.path.insert(0,'../../10-ads-dezembro/storyboard-r1'); import gera_omni as G
from concurrent.futures import ThreadPoolExecutor
G.BASE="Animate this image as the first frame of a cinematic shot. Keep the exact visual style, materials, characters, set, colors and light of the image during the whole shot; do not turn it into another style. The action starts immediately. Nobody speaks. Audio: only soft ambient sound, no music, no voices. No text appears. "
P="He takes two quick steps forward looking up at the glowing ring, jumps toward it with one arm stretched, falls short and lands heavily, dust rises, his shoulders drop. Camera slowly rises and moves closer."
M="She moves the magnifying glass along the paper, stops abruptly, lowers the paper a little and raises one eyebrow staring at the man in front of her. The man's shoulders tense up. Slow push in of the camera."
B=" Movement of rigid blocks at the joints, weighty and precise, blocks stay cubic, no morphing."; I=" Movement of flat illustrated shapes, crisp hard shadows shifting, grain stays, no 3D shading, no morphing."
G.C={'A1':(4,P+B),'A2':(4,M+B),'C1':(4,P+I),'C2':(4,M+I)}; G.img.__globals__['IMG']={k:k for k in G.C}
t=0
with ThreadPoolExecutor(4) as e:
    for r in e.map(G.gera,G.C): print(*r,flush=True); t+=r[2]
print('US$ %.2f'%(t*12/1e6))
