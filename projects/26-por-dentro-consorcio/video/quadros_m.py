# Quadros do #11 em bonecos de madeira (receita do #8)
import sys,os; sys.path.insert(0,'/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video'); import quadros_m as M
from quadros_m import O,NO,RV
os.chdir(os.path.dirname(os.path.abspath(__file__))); D,N,V,F='dono','norma','rival','q/lia.png'
FE="the metalworker (woman about 42, brown skin, black curly hair tied back with a dark green headscarf, gray work overalls, leather gloves)"
ST="a quiet small-town cobblestone street with simple low houses, sunny morning"
Q={
'lia':([],"Character sheet on a plain light gray background of a NEW character in the same wooden figure style, "+FE+": full body front, three quarter and side views, plus four head close-ups: tired sigh, bright idea, big laugh, worried. The man in the attachment must not appear."),
'a1':([D],"in front of the carpentry workshop, "+O+" alone tries to lift one end of an ENORMOUS very long wooden table, five times longer than him, teeth clenched, knees bent; the table does not move. Wide side view, whole table visible."),
'b1':([D,V],"in front of the old small-town city hall entrance: "+O+" walks away toward the camera, head down, hands in his pockets; behind him "+RV+" climbs the entrance steps with a smug smile and a leather briefcase. Medium-wide shot."),
'c1':([D,F],"seen from inside the open door of the carpentry workshop, over the shoulder of "+O+" (back of head at left foreground): across the street, in front of a small metalwork shop with iron bars and plain table frames, "+FE+" sits on a pile of iron tubes, chin on her hand, discouraged. Medium-wide shot."),
'c2':([D,F],"in the middle of "+ST+": "+O+" and "+FE+" shake hands firmly, both with big smiles. Medium two-shot, workshops softly blurred on both sides."),
'd1':([D,F],"wide side view in "+ST+": "+O+" on the left end and "+FE+" on the right end carry together one ENORMOUS very long wooden table with ease, both smiling, walking."),
'e1':([D,F,'../../23-por-dentro-atestado/video/q/g2.png'],"exactly the same place, white wall, wooden crate and light green painted horizontal line high above as in the last attachment; "+O+" stands on the crate and carries "+FE+" sitting on his shoulders: her head and raised fists are clearly ABOVE the green line, both laughing. Full bodies visible."),
'f1':([],"detail shot on a wooden workbench, low camera, only hands visible: from the left a carved wooden hand with an off-white sleeve tilts a glass jar, from the right a carved wooden hand in a leather glove tilts another glass jar, both pouring wooden coins into one bigger glass jar in the center that is half full. A light green cloth under the big jar. No faces."),
'g1':([D,F],"at a workbench with a coffee pot, "+O+" on the left and "+FE+" on the right face each other over one blank sheet of paper; she is signing it with a pen while he watches, pleased. Medium two-shot, frontal."),
'g2':([N,D,F],"at the counter of the small city hall office: "+FE+", wearing a light green armband, talks to "+NO+" across the counter, confident, one open hand; "+O+" waits one step behind her, hands together, calm. Medium three-shot, side view."),
'h1':([N,D],"at the counter of the small city hall office: "+O+" in a ridiculous disguise, a curly blond wig and big dark sunglasses over his usual moustache and green apron, smiles innocently holding a blank envelope; "+NO+" across the counter looks at him with one eyebrow very high. Medium two-shot."),
'i1':([D,F],"on a steep outdoor stone staircase of a small-town street: "+O+" below holds with both arms and his chest the whole weight of a big wooden wardrobe, knees shaking, desperate; above, "+FE+" has just let go of it and looks at her empty hands in alarm. Wide side view."),
'i2':([N,D],"in front of the workshop: "+NO+" holds a blank sheet of paper and points one finger straight at "+O+", who points with both thumbs at his own chest with a shocked 'me?' face. Medium two-shot."),
'j1':([D,F],"over a workbench: "+O+" has a stack of wooden table tops in front of him, "+FE+" has a bundle of iron table legs in front of her, a blank notebook open between them; both look at the notebook, attentive. Medium two-shot, frontal."),
'k1':([D,F],O+" and "+FE+" side by side, heads close together, read one thick blank white booklet held open by both; she holds a magnifying glass over the page. Medium close-up, workshop background."),
'm1':([D,F],"a bright public school classroom with neat rows of new student tables with wooden tops and gray iron legs; "+O+" and "+FE+" in front do a high five, laughing. Medium-wide shot. No children."),
}
if __name__=='__main__':
    if not os.path.exists('q/lia.png'): M.lote(Q,['lia'],n=1)
    M.lote(Q,sys.argv[1:] or [k for k in Q if k!='lia'],n=8); M.folha(Q,nc=6)
