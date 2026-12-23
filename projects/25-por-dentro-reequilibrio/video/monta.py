# Por Dentro #10: custo subiu depois do contrato. Poses, sem clipe.
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'../../22-na-licit'); from base import *
exec(open('../../por-dentro-motor/a.py').read())
OUT='../Licit_PorDentro10_OPrecoSubiu_v1.mp4'
P=Peca([f'n{i:02d}' for i in range(1,13)],gap=0.06); at=P.at; S=P.S; T0=P.T0+.35
ALIAS.update(e1b='e1',b1b='b1',b2b='b2'); PARADO=('i1',); LARGO=('a1','j2','h1')
SH=[(0,'a1'),(A_('n01','agora'),'b1'),(S['n02']-.03,'b2'),(S['n03']-.03,'c1'),(A_('n03','dá'),'c2'),(S['n04']-.03,'d1'),(A_('n04','também'),'d2'),
(S['n05']-.03,'e1'),(A_('n05','todo'),'e2'),(S['n07']-.03,'e1b'),(A_('n07','esse'),'g1'),(S['n08']-.03,'h1'),(A_('n08','errou'),'h2'),(S['n09']-.03,'i1'),(S['n10']-.03,'i2'),(A_('n10','depois'),'i3'),
(S['n11']-.03,'j1'),(A_('n11','o'),'j2'),(A_('n11','enquanto'),'b1b'),(S['n12']-.03,'b2b')]
SQ={'a1':[(0,1)]+R_('n01',[('três',2),('madeira',0),('disparou',3)]),'b1':[(0,0)]+R_('n01',[('dá',1)]),
'b2':[(0,0)]+R_('n02',[('governo',1),('você',0),('220',1),('agora',0),('320',2),('pagando',3)]),
'c1':[(0,0)]+R_('n03',[('parar',1),('péssima',2)]),'c2':[(0,0)]+R_('n03',[('pode',1),('fora',2)]),
'd1':[(0,0)]+R_('n04',[('pedir',1)]),'d2':[(0,0)]+R_('n04',[('não',2),('contrato',0),('muda',1)]),
'e1':[(0,0)]+R_('n05',[('dois',1),('caminhos',2),('primeiro',1)]),'e2':[(0,0)]+R_('n05',[('índice',1),('orçamento',0),('corrigido',1)])+R_('n06',[('você',2),('não',3)]),
'e1b':[(0,2)],'g1':[(0,2)]+R_('n07',[('susto',0),('prever',1),('deixa',0),('inviável',1)]),
'h1':[(0,0)]+R_('n08',[('risco',2)]),'h2':[(0,0)]+R_('n08',[('proposta',1),('também',2)]),
'i1':[(0,1)]+R_('n09',[('agora',0),('conta',2),('mesa',3)]),'i2':[(0,0)]+R_('n10',[('escrito',1),('valendo',2)]),'i3':[(0,0)]+R_('n10',[('perdeu',1),('vez',2)]),
'j1':[(0,0)]+R_('n11',[('confere',1),('aceitar',2)]),'j2':[(0,0)]+R_('n11',[('volta',1),('fechar',2)]),'b1b':[(0,2)],'b2b':[(0,0)]}
CAM={'a1':((1.0,.5,.3),(1.04,.45,.3)),'h1':((1.0,.5,.4),(1.05,.4,.4)),'e2':((1.0,.6,.5),(1.05,.62,.48)),'g1':((1.0,.5,.4),(1.05,.52,.4)),'i1':((1.02,.5,.5),(1.05,.5,.52)),'j2':((1.0,.5,.4),(1.03,.45,.4)),'b1b':((1.08,.5,.45),(1.12,.5,.45))}
IMP=[(at('n10','valendo')-.05,4)]
def notas(A,t):
    def f(d):
        for x,ti,a,v in ((316,at('n09','antes')-.1,'Março','R$ 110'),(697,at('n09','agora')+.02,'Junho','R$ 210')):
            if t<ti: continue
            k=int(255*cl((t-ti)/.2)); [d.text((x,y),s,font=font(z,w),fill=k,anchor='mm') for y,s,z,w in ((560,'NOTA FISCAL',38,600),(616,a,34,500),(732,v,78,600),(815,'madeira de',36,500),(858,'uma mesa',36,500))]; d.line((x-140,656,x+140,656),fill=k,width=4)
    return tinta(A,f)
PAPEL['i1']=notas
def quadro(t):
    t_[0]=t; im,k=plano(t); E=lambda s,p,d=.3,o=1:back((t-at(s,p,occ=o)+.08)/d) if t>=at(s,p,occ=o)-.08 else 0
    if k=='b2':
        a,b=at('n02','220')-.05,at('n02','320')-.05; linhas(im,t,[(at('n02','300')-.05,'O governo paga','R$ 300',0)]+([(a,'Cada mesa custa','R$ 220',0)] if t<b else [(b,'Cada mesa custa','R$ 320',1)]),1235); pill(im,W/2,250,'Menos R$ 20 por mesa',56,BR,VM,E('n02','pagando'))
    if k=='c2': lei(im,'Lei 14.133, art. 156','n03','multa')
    if k=='e1': etiqueta(im,230,640,'Reajuste',E('n05','reajuste'),52,LIM,GRAF)
    if k=='e2': lei(im,'Lei 14.133, art. 92, § 3º','n05','índice'); etiqueta(im,850,330,'12 meses',E('n05','ano') if t<S['n06'] else 1,50,LIM,GRAF); etiqueta(im,400,1290,'3º mês',E('n06','terceiro'),56)
    if k=='e1b': etiqueta(im,715,600,'Reequilíbrio',E('n07','segundo'),52,LIM,GRAF)
    if k=='g1': lei(im,'Lei 14.133, art. 124, II, d','n07','inviável')
    if k=='i1': pill(im,W/2,1400,'+ R$ 100 em cada mesa',60,k=E('n09','pesa'))
    if k=='i2': lei(im,'Lei 14.133, art. 131','n10','valendo')
    if k=='b2b': im=pergunta(im,t,SH[-1][0],'Qual é o índice de reajuste?',at('n12','pergunta')-.1,at('n12','reajuste',True),at('n12','resposta')-.15,('IPCA, depois de 12 meses','do orçamento estimado.'),at('n12','página')-.1,'página 31')
    return im
FIX={'Proficio':'Profissio','Profício':'Profissio','Profisseu':'Profissio','Licite':'Licit','Licite,':'Licit,','Liciti,':'Licit,'}
EVS=lambda:[('papel',at('n01','madeira'),1),('ar',S['n02']+.05,1),('toque',at('n02','300'),.9),('toque',at('n02','220'),.9),('nota',at('n02','320'),.9),('ar',S['n03']+.05,1),('papel',at('n03','multa'),1),('clique',at('n04','também'),1),('ar',S['n05']+.05,1),('nota_mi',at('n05','reajuste'),.7),('toque',at('n06','terceiro'),1),('nota_mi',at('n07','reequilíbrio'),.7),('papel',at('n09','antes')-.1,1),('papel',at('n09','agora'),1),('nota',at('n09','pesa'),.8),('carimbo',at('n10','valendo')-.02,.8),('ar',at('n10','depois'),.8),('nota_sol',at('n11','volta'),1),('ar',SH[-1][0]+.2,.8),('teclas',at('n12','pergunta'),.8),('nota_mi',at('n12','página'),.8)]
exec(open('../../por-dentro-motor/b.py').read())
