import sys; sys.argv=['x']; src=open('monta.py').read().split("if len(sys.argv)>1:")[0]; exec(src)
W_=[(i,L[j][0]) for i,L in SEQ.items() for j in range(1,len(L))][:60]
print(len(W_)); pick=[w for w in W_ if SH[w[0]][1] in ('a3','b3','c1','d1','g3','i1','j1','k2','k1')]
im=Image.new('RGB',(8*200,0)); rows=[]
for i,t0 in pick[::2][:14]:
    row=Image.new('RGB',(4*200,300))
    for c,dt in enumerate((-.05,.02,.1,.2)): row.paste(boneco(i,SH[i][1],math.ceil(t0*SM)/SM+dt).resize((198,297)),(c*200,0))
    rows.append(row)
im=Image.new('RGB',(1600,300*-(-len(rows)//2)))
for n,r in enumerate(rows): im.paste(r,(n%2*800,n//2*300))
im.save('tmp/trans.jpg',quality=88)
