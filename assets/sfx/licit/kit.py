"""Uso do kit: ganho padrao de cada som e traducao dos nomes antigos.
REGRA (usuario, 22/dez/2026; referencia @elevenlabs): som so em acao que importa (transicao, dado principal, clique, digitacao, marca).
Texto de apoio entra mudo. Minimo de 0,3 s entre dois sons. O PICO do som cai no instante da acao."""
import json,os
D=os.path.dirname(os.path.abspath(__file__))+'/'; PICO=json.load(open(D+'pico.json'))
VOL={'ar':.55,'toque':.5,'papel':.6,'nota':.8,'nota_mi':.8,'nota_sol':.8,'clique':.4,'teclas':.35,'fecho':.9,'carimbo':.8}
ANT={'whoosh':'ar','sweep':'ar','pop_soft':'toque','tique':'toque','pop':'papel','pop_low':'papel','gate':'papel','error_click':'toque','register':'nota','coins':'nota_mi','levelup':'nota_sol','ping':'nota','stamp':'carimbo','pause':'clique','play':'clique','chord':'fecho','sting':'fecho','typing':'teclas'}
def eventos(ev,minimo=.3):
    """ev=[(nome,instante,ganho relativo)] -> [(arquivo,inicio,volume)], espacados e com o pico alinhado"""
    P={'fecho':0,'carimbo':1,'nota':2,'nota_mi':2,'nota_sol':2,'teclas':3,'clique':3,'papel':4,'toque':5,'ar':6}; ok=[]
    for e in sorted(ev,key=lambda e:P[e[0]]):
        if all(abs(e[1]-o[1])>=minimo or 'teclas' in(e[0],o[0]) for o in ok): ok.append(e)
    return [(D+n+'.wav',max(0,t-(PICO[n] if n not in('teclas','fecho') else 0)),round(VOL[n]*g,3)) for n,t,g in sorted(ok,key=lambda e:e[1])]
