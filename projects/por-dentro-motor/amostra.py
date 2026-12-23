# folha de conferencia: 1 quadro a cada N s. uso (na pasta video): python3 ../../por-dentro-motor/amostra.py ini fim passo saida
import subprocess,sys,glob
from PIL import Image
a,b,p=map(float,sys.argv[1:4]); T=[]; t=a
while t<b: T.append(round(t,1)); t+=p
n=1; ps=[subprocess.Popen(['python3','monta.py']+[str(x) for x in T[i::n]],stdout=subprocess.DEVNULL) for i in range(n)]; [q.wait() for q in ps]
c=10; o=Image.new('RGB',(c*200,-(-len(T)//c)*356))
for i,x in enumerate(T): o.paste(Image.open(f'tmp/q_{x:05.1f}.jpg').resize((198,352)),(i%c*200,i//c*356))
o.save(sys.argv[4],quality=88)
