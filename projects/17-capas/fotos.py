# Fotos das capas de "O governo compra isso" (gpt-image-2, 1024x1536). Sem texto, sem marca, sem orgao.
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
B=" Editorial documentary photograph in Brazil, vertical composition, natural warm light, rich contrast, shallow depth of field, 35mm. The main subject fills the lower two thirds of the frame; the upper third is calm, darker and out of focus. Absolutely no text, no letters, no logos, no brand names, no watermark."
P={'obra':"A confident Brazilian contractor woman in her 40s, white hard hat, dark green work vest, standing in a public school classroom under renovation, holding rolled plans, stacked school chairs and a ladder behind her, fresh green paint on half of the wall.",
'merenda':"Close, appetizing: a school canteen cook's gloved hands serving a plate with rice, beans, grilled meat strips and salad over a steel counter, big steaming trays in front, blurred children waiting in line behind.",
'informatica':"A Brazilian computer shop owner, man in his 30s with a beard, carrying a tall stack of closed notebooks (laptops) toward the camera in a public school computer lab, rows of monitors glowing behind him.",
'ar':"A Brazilian air conditioning technician, man in his 50s with a gray mustache, on a ladder, looking at the camera with a slight smile while installing a white split wall air conditioner in an office, screwdriver in hand.",
'uniforme':"A Brazilian seamstress in her 50s in a small garment workshop, proudly holding up a dark green school polo shirt with lime green collar, towers of folded school uniforms on the table in front of her, sewing machines behind."}
P.update({
'laudo':"A Brazilian woman engineer in her 40s, dark green field vest over a white shirt, standing on a sidewalk in front of a plain two-storey commercial building in a southern Brazilian town, holding a clipboard and a laser distance meter, looking at the camera with a calm half smile, overcast neutral white daylight.",
'pintura':"A Brazilian painting contractor, man in his 40s, white cap and paint-stained green overalls, rolling fresh white paint on the outside wall of a plain single-storey public building, long roller in both hands, looking over his shoulder at the camera with a smile, ladder and paint buckets beside him, neutral white daylight.",
'enxoval':"A Brazilian woman shop owner in her 50s in a small bed and bath store, carrying a tall stack of folded white and dark green duvets and towels toward the camera, smiling, shelves full of folded bed linen behind her, neutral white light."})
B=B.replace('natural warm light','neutral white light') if set(sys.argv[1:])&{'laudo','pintura','enxoval'} else B
def f(k): return k,subprocess.run(['python3','../../scripts/gera_imagem.py','openai',P[k]+B,f'fotos/{k}.png','--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium'],capture_output=True,text=True).stdout[-200:]
with ThreadPoolExecutor(5) as e:
    for r in e.map(f,sys.argv[1:] or P): print(*r)
