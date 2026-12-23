# Atuacao do #10 em stop motion (motor em 21-por-dentro-inexequivel/video/poses.py)
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,'/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video'); import poses as A
from concurrent.futures import ThreadPoolExecutor
H=A.H
P={
'a1':["the seesaw is almost LEVEL: on the right end there are only THREE thin planks, and "+H+" on the left end sits lower, feet near the ground, smiling proudly at the camera with one thumb up. Same fulcrum in the same place.","the seesaw is tilted only a little to the right: the timber stack on the right end has half its height, and "+H+" on the left end is lifted halfway up, looking at the stack with raised eyebrows, uneasy.",H+", still high up, turns his face to the camera, mouth wide open in panic, both arms hugging the seesaw board."],
'b1':[H+" stands up straight beside the desk and pulls both apron pockets inside out, showing they are empty, sad face; no banknotes in the air.",H+" pats the top of the desk with one hand, calm, small resigned smile, no banknotes in the air."],
'b2':[H+" types on the small calculator with one finger, looking at it.","he stares at the calculator with wide eyes, eyebrows high, pencil dropped on the table.","he holds his head with both hands, elbows on the table, mouth turned down, looking at the camera."],
'c1':["he opens one eye and peeks sideways with a sly smile, arms still crossed.","his arms are uncrossed, hands on his knees, he looks to the left with wide worried eyes, mouth turned down."],
'c2':[H+" now holds the sheet with both hands and reads it, mouth open in alarm; the woman's arm is lowered.",H+" hides the lower half of his face behind the sheet, only his guilty eyes visible; the woman shakes one raised index finger."],
'd1':["he presses the phone to his ear and joins his free hand in front of his chest, begging, eyebrows up in the middle.","he looks at the receiver held in front of his face, disappointed, mouth turned down."],
'd2':["her receiver is now back on the phone base out of frame, her hand resting flat on the desk; she looks at the camera and shakes her head, eyes closed, lips pressed.","her other index finger is raised in a clear no; same unimpressed stare."],
'e1':[H+" points with his left arm at the street on the left, head turned to the left.",H+" points with his right arm at the street on the right, head turned to the right."],
'e2':[H+" points with one arm along the clothesline toward the distant green sheet, hopeful smile.",H+" looks at the camera, showing three raised fingers on one hand, resigned face.",H+" sits on the ground beside the third sheet, chin on his hand, bored."],
'g1':[H+" drops both arms and looks at the camera with a stunned face, mouth hanging open.",H+" reaches one finger to touch the small plank and the storekeeper pulls the cushion back, protective."],
'h1':["the man with the moustache drops the drama and looks at the woman sideways, one eye open, checking whether it worked.","the woman shakes her head with one raised index finger; the man with the moustache looks down, both hands on his knees, embarrassed."],
'h2':["he looks up at the camera with a forced innocent toothy smile, the notebook lowered to his chest.","he hides the notebook behind his back, looking sideways, lips pressed as if whistling."],
'i1':["the left sheet is there, but the right sheet is not on the table yet; the right hand is open and empty resting on the table edge.","the right index finger points at the middle of the right sheet.","both hands rest flat, one on the lower edge of each sheet."],
'i2':["the woman now holds the green folder alone against her chest and nods; the man with the moustache has both hands on the counter, hopeful.","the woman puts the green folder on the counter and presses a wooden rubber stamp on it; the man with the moustache smiles, relieved."],
'i3':[H+" stands at the shutter and knocks on it with his fist, worried, the green folder under his arm.",H+" stands with his forehead leaning on the closed shutter, shoulders dropped, arms hanging, the green folder in one hand."],
'j1':["she brings the right sheet close to her glasses, eyes narrowed.","she puts both sheets down on the green folder and nods with a restrained smile."],
'j2':[H+" raises both fists, laughing with eyes closed.",H+" gives a thumbs up to the camera with a calm confident smile."],
}
if __name__=='__main__':
    os.chdir(A_); T=[(f'p/{k}_{i+1}.png',f'q/{k}.png',t) for k,v in P.items() if not sys.argv[1:] or k in sys.argv[1:] for i,t in enumerate(v)]
    with ThreadPoolExecutor(3) as e:
        for r in e.map(lambda a:A.pose(*a),T):
            if 'existe' not in r[1]: print(*r,flush=True)
    from PIL import Image
    L=[(k,[f'q/{k}.png']+[f'p/{k}_{i+1}.png' for i in range(len(v))]) for k,v in P.items()]; im=Image.new('RGB',(8*240,-(-len(L)//2)*362))
    for j,(k,fs) in enumerate(L):
        for i,f in enumerate(fs):
            if os.path.exists(f): im.paste(Image.open(f).convert('RGB').resize((239,359)),((j%2*4+i)*240,j//2*362))
    im.save('p/folha.jpg',quality=88)
