# Por Dentro #11: consorcio. Poses, sem clipe.
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'../../22-na-licit'); from base import *
exec(open('../../por-dentro-motor/a.py').read())
OUT='../Licit_PorDentro11_Consorcio_v1.mp4'
P=Peca([f'n{i:02d}' for i in range(1,15)],gap=0.06); at=P.at; S=P.S; T0=P.T0+.35
ALIAS.update(x1=('../../23-por-dentro-atestado/video/','g2'),g2b='g2',k1b='k1'); PARADO=(); LARGO=('d1','a1')
SH=[(0,'a1'),(S['n02']-.03,'x1'),(S['n03']-.03,'b1'),(S['n04']-.03,'c1'),(S['n05']-.03,'c2'),(A_('n05','o'),'d1'),(S['n06']-.03,'e1'),(S['n07']-.03,'f1'),(S['n08']-.03,'g1'),(A_('n08','é'),'g2'),
(S['n09']-.03,'g2b'),(A_('n09','não'),'h1'),(S['n10']-.03,'i1'),(A_('n10','atrasou'),'i2'),(S['n11']-.03,'j1'),(S['n12']-.03,'k1'),(S['n13']-.03,'m1'),(S['n14']-.03,'k1b')]
SQ={'a1':[(0,0)]+R_('n01',[('escola',1),('você',2)]),'x1':[(0,0)]+R_('n02',[('edital',2),('200',0),('entregou',2)]),
'b1':[(0,0)]+R_('n03',[('aqui',1),('empresa',2)]),'c1':[(0,0)]+R_('n04',[('serralheria',1),('problema',2),('já',0),('não',1)]),
'c2':[(0,1)]+R_('n05',[('juntas',2),('uma',0)]),'d1':[(0,0)]+R_('n05',[('disso',1),('é',0),('consórcio',2)]),
'e1':[(0,1)]+R_('n06',[('220',0),('passou',2)]),'f1':[(0,1)]+R_('n07',[('patrimônio',0),('da',2)]),
'g1':[(0,0)]+R_('n08',[('compromisso',1),('empresa',2)]),'g2':[(0,0)]+R_('n08',[('fala',1),('prefeitura',2)]),'g2b':[(0,2)],
'h1':[(0,0)]+R_('n09',[('nem',1),(4.75,2)]),'i1':[(0,1)]+R_('n10',[('falhar',0),('tudo',2)]),'i2':[(0,1)]+R_('n10',[('prefeitura',0),('você',2)]),
'j1':[(0,0)]+R_('n11',[('faz',1),('recebe',2),('alguém',3)]),'k1':[(0,0)]+R_('n12',[('proibir',1),('explicar',2)]),'m1':[(0,1)]+R_('n13',[('registrem',0),('contrato',1),('mãos',2)]),'k1b':[(0,0)]}
CAM={'e1':((1.0,.45,.5),(1.03,.45,.4)),'x1':((1.0,.45,.5),(1.03,.45,.4)),'c1':((1.02,.5,.5),(1.12,.62,.42)),'a1':((1.0,.5,.4),(1.05,.6,.4)),'d1':((1.0,.5,.4),(1.03,.5,.4))}
IMP=[(at('n10','tudo')-.05,4)]
def quadro(t):
    t_[0]=t; im,k=plano(t); E=lambda s,p,d=.3,o=1:back((t-at(s,p,occ=o)+.08)/d) if t>=at(s,p,occ=o)-.08 else 0
    if k=='a1': etiqueta(im,330,830,'400 mesas',E('n01','400'),56,LIM,GRAF)
    if k=='x1': etiqueta(im,250,222,'200 mesas',E('n02','200'),50,LIM,GRAF); etiqueta(im,500,880,'120',E('n02','120'),64); lei(im,'Lei 14.133, art. 67, § 2º','n02','atestado') if 0 else None
    if k=='c1': etiqueta(im,800,1000,'100',E('n04','100'),64)
    if k=='e1':
        etiqueta(im,190,205,'200 mesas',ease((t-SH[6][0])/.3),46,LIM,GRAF); etiqueta(im,505,880,'120',E('n06','120'),58); etiqueta(im,505,415,'100',E('n06','100'),58); pill(im,W/2,1660 if 0 else 1590,'',1,k=0); pill(im,W/2,1450,'Lei 14.133, art. 15, III',34,BR,(40,46,56),E('n06','atestados')) if t<at('n06','220')-.08 else pill(im,W/2,1450,'120 + 100 = 220',60,GRAF,LIM,E('n06','220'))
    if k=='g1': lei(im,'Lei 14.133, art. 15, I e II','n08','compromisso')
    if k=='h1': lei(im,'Lei 14.133, art. 15, IV','n09','licitação')
    if k=='i1': lei(im,'Lei 14.133, art. 15, V','n10','responde')
    if k=='k1': lei(im,'Lei 14.133, art. 15','n12','proibir')
    if k=='m1': lei(im,'Lei 14.133, art. 15, § 3º','n13','consórcio')
    if k=='k1b': im=pergunta(im,t,SH[-1][0],'O edital aceita consórcio?',at('n14','pergunta')-.1,at('n14','consórcio',True),at('n14','resposta')-.15,('Sim, com até duas','empresas por consórcio.'),at('n14','página')-.1,'página 9')
    return im
FIX={'Proficio':'Profissio','Profício':'Profissio','Profissa':'Profissio','Licite':'Licit','Licite,':'Licit,','Liciti,':'Licit,'}
EVS=lambda:[('toque',at('n01','400'),1),('ar',S['n02']+.05,1),('nota',at('n02','200'),.7),('toque',at('n02','120'),1),('ar',S['n04']+.05,1),('toque',at('n04','100'),1),('nota_mi',at('n05','juntas'),.7),('nota_sol',at('n05','consórcio'),.8),('toque',at('n06','120'),1),('toque',at('n06','100'),1),('nota_sol',at('n06','220'),1),('papel',at('n08','compromisso'),1),('ar',at('n09','não'),.8),('papel',at('n09','nem'),1),('clique',at('n10','tudo'),1),('ar',S['n11']+.05,.8),('papel',at('n12','edital'),1),('nota',at('n13','registrem'),.7),('ar',SH[-1][0]+.2,.8),('teclas',at('n14','pergunta'),.8),('nota_mi',at('n14','página'),.8)]
exec(open('../../por-dentro-motor/b.py').read())
