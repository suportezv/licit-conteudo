# Comparacao de estilos do Por Dentro: as mesmas duas cenas em cinco linguagens.
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
C={'1':"SCENE: a small-business carpentry owner (Brazilian man about 50, moustache, green work apron over off-white shirt) alone at the bottom of a deep dark round shaft, looking up worried; high above him a thin glowing lime ring runs around the shaft wall, a cold beam of light falls on him. Low dramatic camera.",
'2':"SCENE: over the shoulder of the same carpentry owner (Brazilian man about 50, moustache, green work apron), a government procurement official (Brazilian woman about 55, gray curly hair in a bun, glasses, dark green cardigan) sits at her desk studying one plain sheet of paper through a big magnifying glass, one eyebrow raised, suspicious. Office with shelves of folders."}
S={'A':"STYLE: high-end voxel block world. Everything, people included, is built from cubic blocks: cube heads, box bodies and limbs, flat pixel-simple faces with clear expression from brows and eyes. But with blockbuster cinematography: ray-traced global illumination, volumetric light and dust, wet and worn block materials with fine micro-texture, dense detailed set built of thousands of small blocks, anamorphic depth of field, strong key light and rim light. Adult, serious, cinematic; not a toy, not a videogame screenshot, no game interface.",
'B':"STYLE: engineering cutaway documentary 3D render. Simple low-poly human figures of realistic adult proportions with faceted planes and simple but expressive faces, in a photorealistic, precisely detailed architectural set shown partly in section cut, clean studio-quality physically based render, crisp shadows, technical, intelligent and adult. Not cartoonish, no big eyes.",
'C':"STYLE: bold editorial illustration in motion, as in a premium business magazine: flat graphic shapes with fine grain and sharp hard shadows, strong diagonal composition, realistic adult proportions, limited palette of only four inks, confident linework-free forms, screen-print texture. Sophisticated, adult, no cartoon eyes.",
'D':"STYLE: photorealistic live-action film still, real Brazilian people with natural skin, real materials, surreal but physically built set, cinematic 35mm anamorphic, high contrast soft key light, prestige TV drama.",
'E':"STYLE: handcrafted stop-motion miniature: figures and set made of matte cut cardboard, paper and balsa wood with visible fibers, folds and edges, adult proportions, minimal faces made from paper planes, macro photography of a real architectural scale model, tactile, precise, elegant. Not childish."}
E=" Single vertical film frame. Palette: deep forest green #243D32, near-black #101218, off-white, lime green #A8F27A only as single accent. Neutral white balance, no yellow or orange tint. Main action in the middle, bottom quarter simple. Absolutely no readable text, letters, numbers or logos."
def f(k):
    o=k+'.png'
    if os.path.exists(o): return k,'ok'
    return k,subprocess.run(['python3','../../../scripts/gera_imagem.py','openai',S[k[0]]+' '+C[k[1]]+E,o,'--modelo','gpt-image-2','--tamanho','1024x1536','--qualidade','medium'],capture_output=True,text=True).stdout.strip()[-80:]
if __name__=='__main__':
    with ThreadPoolExecutor(8) as e:
        for r in e.map(f,[s+c for s in S for c in C]): print(*r,flush=True)
