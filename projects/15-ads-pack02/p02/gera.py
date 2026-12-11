# P2_02 Norma, "Nao e so obra": tres clipes do Omni + fala dos cartoes em TTS da Norma; fecho do P2_01.
import sys,os
R1='/home/user/licit-conteudo/projects/10-ads-dezembro/'
sys.path.insert(0,'/home/user/licit-conteudo/projects/15-ads-pack02/p01'); import gera as P1
G=P1.G
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FL=P1.FL
G.IMG={'c1':R1+'storyboard-r1/q06','c2':R1+'storyboard-r2/r09','c4':R1+'storyboard-r1/q10'}
G.C={
'c1':(7,FL+"She looks up from the papers to the camera and says, word for word, matter-of-fact: \"Semana passada eu comprei trezentos mil reais em computadores. De uma empresa de outro estado.\""),
'c2':(4,FL+"She says to the camera, word for word, with a small disappointed shrug: \"A daqui não apareceu.\""),
'c4':(5,FL+"She says to the camera, word for word, warm and sincere: \"Eu prefiro comprar de quem está perto.\""),
}
P1.TTS={'c3':'[casually] E não é só obra. O governo compra computador, merenda, ar-condicionado. Tem coisa aberta agora.'}
P1.CHAVE={'c3':['merenda','condicionado']}
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    ks=sys.argv[1:] or list(G.C)+['c3']
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(G.gera,[k for k in ks if k in G.C]))
    tot=sum(t for _,_,t in res); [print(r) for r in res]; print('tokens de video',tot,'~US$ %.2f'%(tot*12/1e6))
    for k in ks:
        if k in G.C and os.path.exists(f'omni/{k}.mp4'): print(G.voz(k))
        if k in P1.TTS: print(P1.tts(k))
