# Quadros do #10 em bonecos de madeira (receita do #8)
import sys,os; sys.path.insert(0,'/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video'); import quadros_m as M
from quadros_m import O,NO
os.chdir(os.path.dirname(os.path.abspath(__file__))); D,N='dono','norma'
YD="the dirt yard of the carpentry workshop, painted wall with darker green lower half, sunny day"
Q={
'a1':([D],"wide side view in "+YD+": one big old wooden playground SEESAW. On the RIGHT end, pressed down to the ground, a very tall heavy stack of raw timber planks. On the LEFT end, lifted high up in the air, sits "+O+", legs dangling, gripping the handle, shocked face looking down. Whole seesaw visible."),
'b1':([D],"at the gate of a small Brazilian public school: "+O+" sets down one finished wooden school desk on the sidewalk, bending slightly, worried face, while two small blank light green paper banknotes float out of his apron pocket. Medium-wide shot. No children."),
'b2':([D],"close shot at his workbench: "+O+", pencil in hand, does math on a blank notebook beside a small calculator with blank screen; a school desk leg and a wood sample near his hand. Concentrated face."),
'c1':([D],"in front of the workshop with its metal roll-up door closed: "+O+" sits on top of a finished school desk, arms crossed, chin up, eyes closed, stubborn like someone on strike; stacks of finished desks beside him. Medium-wide shot."),
'c2':([N,D],"at the open gate of the workshop yard: on the left "+NO+" holds out one blank sheet of paper toward "+O+" on the right, serious; he looks at the paper with wide eyes, gulping. Medium two-shot."),
'd1':([D],"in his workshop "+O+" talks on an old beige corded telephone with a charming exaggerated salesman smile, twisting the cord around one finger. Medium close-up."),
'd2':([N],"in her small city hall office "+NO+" holds a beige telephone receiver away from her ear, looking straight at the camera with one eyebrow very high, unimpressed. Medium close-up."),
'e1':([D],"a quiet small-town street corner where the cobblestone street splits in TWO narrower streets, one going left and one going right, simple low houses; "+O+" stands at the split seen from three quarter back, scratching his head, a closed blank document under his arm. Wide shot. No signs."),
'e2':([D],"in the yard, a long clothesline goes from the left foreground to the far right background, with exactly twelve blank white paper sheets hanging in a row from wooden clothes pegs, the LAST one far away is light green. "+O+" stands beside the third sheet, looking along the line toward the distant green one. Wide shot, depth."),
'g1':([D],"inside a small timber store with completely EMPTY shelves: the storekeeper, a chubby bald man with a gray apron, presents one single wooden plank lying on a dark green velvet cushion like a jewel, solemn; "+O+" in front of him leans back with wide eyes and hands on his cheeks, shocked. Medium two-shot."),
'h1':([N,D,'q/a1.png'],"exactly the same yard and the same seesaw as in the last attachment, but now nearly level: on the RIGHT end only ONE thin plank lies; on the LEFT end sits the workshop owner with the moustache, low near the ground, one hand theatrically on his forehead, complaining; "+NO+" stands behind the middle of the seesaw, arms crossed, looking at him, unconvinced. Wide side view."),
'h2':([D],"at his workbench "+O+" stares at a blank notebook held open with both hands, sudden embarrassed grimace as he discovers his own mistake, an eraser and crumpled blank papers around. Medium close-up, frontal."),
'i1':([D],"close-up from directly above of a wooden workbench: two carved wooden hands with off-white sleeves lay two blank white paper sheets side by side, one on the left and one on the right, both sheets straight and fully visible; wood shavings around. No face."),
'i2':([N,D],"at the counter of the small city hall office, side view: "+O+", serious and confident, hands a light green folder to "+NO+", who reaches for it. Medium two-shot."),
'i3':([D],"in the corridor of the small city hall: the counter window is closed with a gray metal shutter; "+O+" arrives running with the light green folder in his raised hand, mouth open, one foot in the air. Medium-wide side view."),
'j1':([N],"at her desk "+NO+" compares two blank paper sheets, one in each hand, a magnifying glass on the desk and an open light green folder in front of her, attentive, one eyebrow raised. Medium close-up, frontal."),
'j2':([D,'q/a1.png'],"exactly the same yard and seesaw as in the last attachment, but now the seesaw is perfectly HORIZONTAL and balanced: on the right end the same tall timber stack, on the left end sits "+O+" together with a big light green cloth sack beside him; he smiles relieved, both feet almost touching the ground. Wide side view."),
}
if __name__=='__main__': M.lote(Q,sys.argv[1:],n=8); M.folha(Q,nc=6)
