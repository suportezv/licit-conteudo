import glob
from PIL import Image
f=sorted(glob.glob('tmp/q_*.jpg')); im=Image.new('RGB',(12*165,-(-len(f)//12)*294))
for i,p in enumerate(f): im.paste(Image.open(p).resize((164,292)),(i%12*165,i//12*294))
im.save('tmp/folha.jpg')
