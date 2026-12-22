# Quadros do #9 em bonecos de madeira (receita do #8: 21-por-dentro-inexequivel/video/quadros_m.py)
import sys,os; sys.path.insert(0,'/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video'); import quadros_m as M
from quadros_m import O,NO
os.chdir(os.path.dirname(os.path.abspath(__file__))); D,N='dono','norma'; SEAL="blank sheet of paper with one round light green paper seal"
W="the wall of a small town city hall, off-white with green lower half"
Q={
'a1':([D],"a very tall closed old wooden double door of a small town city hall, with a large iron keyhole; "+O+", small at its foot, seen three quarter from the front, hands on hips, looks up at it puzzled. Beside the door, a low glass window; behind the glass, inside, a big light green key hangs on a hook. Low wide angle, sunny morning."),
'a2':([D],"camera inside a city hall room looking out: "+O+" stands outside with his face pressed flat against the window glass, nose and moustache squashed, both palms on the glass, eyes looking down at a big light green key lying on the table on the near side of the glass. Comic close-up."),
'b1':([D],"a happy client, a woman with curly brown hair and white blouse, hands a "+SEAL+" to "+O+" across the brand new wooden dining table he just delivered in her sunny living room. Both beaming. Medium two-shot."),
'c1':([D],"at his desk in the workshop, "+O+" pins a big round light green paper rosette on his own chest with a very proud face and closed eyes, a blank sheet and a pen in front of him. Comic."),
'c2':([N],NO+" holds a blank sheet of paper by one corner with two fingers, away from her body, looking straight at the camera with one eyebrow very high, totally unimpressed. Medium close-up, small city hall office."),
'd1':([D],"on the hood of a small old white Brazilian car parked in a street, a chubby man with sunglasses, open floral dark green shirt and a cheeky grin signs a blank sheet with a pen, while "+O+" next to him looks nervously over his shoulder like a lookout. Medium shot."),
'd2':([N,D],"at the counter of the small city hall office: on the left "+NO+" stretches an open empty palm, waiting, serious; on the right "+O+" and a chubby man with sunglasses and floral dark green shirt freeze stiff with wide open mouths, showing their empty trouser pockets turned inside out. Medium three-shot."),
'd3':([D],O+" sits on a plastic chair on the sidewalk OUTSIDE a tall closed dark green gate, chin on hand, bored, now with a very long gray carved wooden beard reaching his knees, a small bird perched on his head, dry leaves on the ground. Comic wide shot, day."),
'e1':([D],"a bright private school classroom with neat rows of new wooden student tables; "+O+" stands in front with open arms, proud happy smile of someone who remembers. Wide shot. No children."),
'e2':([D],"a school principal, a dark-skinned woman with short black hair, glasses and white blazer, stamps a blank sheet at her desk; "+O+" leans over the desk watching, delighted. Medium two-shot, school office."),
'f1':([D],"close-up from above of a workbench: only the two carved wooden hands and off-white sleeves of the carpenter putting a "+SEAL+" and a small blank white receipt together inside an open light green folder. Wood shavings around. No face."),
'g1':([D],"extreme low angle in the workshop yard: an enormous tower of stacked wooden school tables reaching up to the blue sky; at its foot small "+O+" leans back looking up with open mouth, holding one small sheet of paper."),
'g2':([D],"in the workshop, a plain white wall with one horizontal light green painted line high above; "+O+" stands on tiptoe on ONE low wooden crate, stretching one arm up and falling clearly short of the line. Full body."),
'h1':([D],"a cozy small Brazilian restaurant with new wooden tables; a cook with white hat and apron gives a "+SEAL+" to "+O+", both smiling. Medium two-shot."),
'h2':([D],"a small office with new wooden desks; a young manager, woman with a ponytail and light gray blazer, slides a "+SEAL+" across the desk to "+O+", who grabs it eagerly. Medium two-shot."),
'h3':([D,'q/g2.png'],"exactly the same place, wall and light green painted line as in the last attachment; "+O+" stands on top of THREE stacked wide wooden crates of different wood tones, his head and raised fists now clearly ABOVE the light green line that passes behind his chest, celebrating. Full body."),
'i1':([D],"two doors side by side on "+W+": on the left a huge gray iron door with a big padlock; on the right a small modest wooden door painted light green, wide open, daylight inside. "+O+", three quarter from the back, scratching his head, turns to the small open door with a hopeful smile."),
'j1':([D],"in front of a small white neighborhood health post, "+O+" carries a new wooden bench on his shoulder toward a neat row of finished wooden benches by the entrance smiling proudly. Wide shot, sunny morning. No signs."),
'j2':([D],"at the entrance of the small health post, a nurse with plain white uniform and black hair in a bun hands a "+SEAL+" to "+O+", who receives it with both hands, moved and grateful. Medium two-shot."),
'k1':([D,'q/a1.png'],"exactly the same building, window and very tall dark brown wooden double door as in the last attachment, but now the door is opening wide with bright daylight coming from inside; small "+O+" stands in front, seen three quarter from the back, resting a big light green key on his shoulder. Low wide angle, cheerful."),
'l1':([D],"medium close-up of "+O+" walking through an open city hall doorway toward the camera, a light green folder under one arm, confident happy smile, the other hand waving. Soft bright background."),
}
if __name__=='__main__': M.lote(Q,sys.argv[1:],n=7); M.folha(Q,nc=7)
