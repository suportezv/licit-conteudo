# Fotos de capa em bonecos de madeira
import sys,os; sys.path.insert(0,'/home/user/licit-conteudo/projects/21-por-dentro-inexequivel/video'); import quadros_m as M
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__))); D=[M.V8+'q/dono.png']; F=" The upper half of the frame around the head stays simple; the head is in the upper middle; bottom third simple and uncluttered."
P={
'pd8m':"close-up inside a deep square hole dug in brown earth: "+M.O+" holds his cheeks with both hands, mouth open in a comic scare, looking up at the camera; behind him on the earth wall a straight wide light green painted stripe above his head; daylight from above, bright and clear."+F,
'aviso15m':"at his desk in the bright workshop, "+M.O+" with an open laptop, happy and surprised, points with one finger to a blank wall calendar behind him that has gray empty squares and only one light green square. Medium shot."+F,
}
with ThreadPoolExecutor(2) as e: print(*e.map(lambda k:M.gera(f'fotos/{k}.png',D,P[k]),P))
