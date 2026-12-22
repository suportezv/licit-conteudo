# Ilustracoes 3D das capas do Por Dentro da Licitacao (gpt-image-2).
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
B=" Premium stylized low-poly 3D render, chunky toy-like diorama, soft studio lighting, very dark green-black background (#101218 to #243D32), lime green (#A8F27A) glowing accents, deep forest green and off-white materials, crisp shadows, high contrast, cinematic. Vertical composition: the hero object is big and centered in the upper 60 percent of the frame; the bottom 40 percent is a clean dark floor fading to near black. Absolutely no text, no letters, no numbers, no logos."
P={'pd1':"A winners podium: on the highest step stands a gray blocky character with a worried face and slumped shoulders; on the second step a blocky character in a green jacket with glasses celebrates with both arms raised under a lime spotlight.",
'pd2':"A blocky businessman character in a green jacket pushing a tall stack of white document folders and papers toward a massive closed security gate with a glowing lime frame.",
'pd3':"A giant white contract document standing upright, wrapped in thick metal chains with a huge golden padlock in front, lime rim light around it.",
'pd4':"A huge open steel bank vault door with golden coins spilling out, and in front a small blocky businessman character in a green jacket holding an empty open wallet, looking up at the coins.",
'pd5':"A small blocky shopkeeper character in a green apron walking confidently through a small glowing lime side door, beside an enormous closed classical government building facade with columns.",
'pd6':"A warehouse shelf wall packed with dozens of cardboard boxes; in front, a blocky warehouse worker in a green vest sits on a single box, waiting, looking at an old telephone on the floor lit by a lime spotlight.",
'pd7':"A miniature classical city hall building with columns, out of whose open door unrolls a gigantic long white paper list with lime check marks and gray blank bars, cascading down the stairs toward the viewer; a small blocky businessman in green jacket studies it with a big magnifying glass."}
def f(k): return k,subprocess.run(['python3','../../scripts/gera_imagem.py','openai',P[k]+B,f'fotos/{k}.png','--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium'],capture_output=True,text=True).stdout.strip()[-60:]
with ThreadPoolExecutor(7) as e:
    for r in e.map(f,sys.argv[1:] or P): print(*r)
