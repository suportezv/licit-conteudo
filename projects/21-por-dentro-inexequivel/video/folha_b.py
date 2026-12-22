from PIL import Image,ImageDraw
import quadros as A
K=list(A.Q); im=Image.new('RGB',(8*250,3*375))
for i,k in enumerate(K):
    try: im.paste(Image.open(f'q/{k}.png').convert('RGB').resize((250,375)),(i%8*250,i//8*375)); ImageDraw.Draw(im).text((i%8*250+8,i//8*375+6),k,fill='white')
    except Exception as e: print(k,e)
im.save('q/folha.jpg',quality=90); print(len(K))
