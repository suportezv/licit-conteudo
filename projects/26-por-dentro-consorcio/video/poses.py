# Atuacao do #11 em stop motion (motor em 21-por-dentro-inexequivel/video/poses.py)
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,'/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video'); import poses as A
from concurrent.futures import ThreadPoolExecutor
H=A.H
W="the woman with the headscarf"
P={
'a1':[H+" has let go of the table and stands bent, hands on his knees, out of breath, tongue slightly out.",H+" sits on the ground leaning against the table leg, wiping his forehead with his forearm, defeated."],
'b1':[H+" has stopped, turned his head back over his shoulder toward the man in the gray suit, sad eyes; the man in the suit adjusts his tie, smug, further up the steps.",H+" looks at the camera and shrugs with both palms up, mouth turned down; the man in the suit is entering the door, seen from behind."],
'c1':[W+" sighs with her head thrown back and both arms hanging.",W+" has lifted her head and waves one hand toward the camera, small smile.",H+" in the foreground has raised one hand to wave at her; she stands up from the pile of tubes and waves back."],
'c2':[H+" and "+W+" are not shaking hands: they stand facing each other, he scratches his head and she holds her chin, both thinking.",H+" and "+W+" have let go of the hands; both raise one index finger at the same time with wide happy eyes, same idea."],
'd1':["both have taken one step forward to the right: opposite legs in front, the table a little higher.",H+" and "+W+" look at each other laughing, table held at the same height."],
'e1':[W+" sits on his shoulders with both arms DOWN, hands on his head, looking up at the green line, her head just below the line; he looks up too, tense.",W+" raises only one arm, fist far above the green line, laughing at the camera; he laughs too."],
'f1':["the glass jar in the center is almost empty, only a few wooden coins at the bottom, coins falling from both small jars.","the glass jar in the center is completely full to the top, the two small jars are empty, last coins falling."],
'g1':[H+" is the one holding the pen and signing the sheet; she watches him, smiling.","the pen is on the table; "+H+" ties a light green ribbon around the woman's upper arm; she looks at the camera proudly, chin up."],
'g2':[W+" turns her head back to the man with the moustache and he gives her a thumbs up; the older woman with the bun writes on her clipboard.","the older woman with the bun looks at "+W+" and nods, restrained smile; "+W+" has one hand on her own chest, confident."],
'h1':["the older woman with the bun has pulled the blond wig up with one hand, showing his real dark hair; he freezes with a guilty grimace.","the wig and the sunglasses are off, lying on the counter; he looks down, embarrassed, hands behind his back; the older woman shakes one raised index finger."],
'i1':[W+" is holding the top of the wardrobe with both hands, both carry it together, calm smiling faces.",H+" is lower, almost squashed, one knee on a step, the wardrobe leaning on his back, face in agony; she covers her mouth with both hands."],
'i2':[H+" points with one arm to the side, out of frame, blaming someone else; the older woman with the bun keeps pointing at him.",H+" drops his arms and shoulders, head down, accepting; the older woman holds the sheet of paper toward him."],
'j1':[H+" points at the stack of wooden table tops with one finger and taps his own chest with the other hand, looking at her.",W+" points at the iron legs and taps her own chest, looking at him; he nods.",H+" and "+W+" shake hands over the notebook, serious and satisfied."],
'k1':[W+" lowers the magnifying glass and points with one finger at a spot on the page, eyebrows up; he leans closer, eyes wide.",H+" and "+W+" look at each other with relieved big smiles, the booklet lowered."],
'm1':[H+" and "+W+" stand side by side with arms crossed, looking at the camera, proud smiles.",H+" and "+W+" bend and place both hands on the nearest student desk, checking that it is firm, happy."],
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
