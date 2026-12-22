# 06/01 Dona Norma: a primeira coisa que eu olho (clima expediente)
import sys; sys.path.insert(0,'..'); import motor as M
I={'e1':'../../18-direcao-janeiro/norma_expediente','e2':'b','e3':'d','e4':'c','e6':'e'}
C={
'e1':(8,"She turns from the desk to the camera as if interrupted at work and says, word for word, dry and direct: \"Quando eu abro uma proposta, eu não começo pelo preço. O preço o sistema já me mostrou.\""),
'e2':(6,"She taps the paper once with the pen, looks at the camera over her glasses and says, word for word: \"Eu começo pela descrição. É isso mesmo que o edital pediu?\""),
'e3':(7,"Nobody speaks in this clip. Only the hands: the pen tip slides slowly down the page line by line, pausing at four lines, then the left hand turns the page. Only paper sounds."),
'e4':(8,"She looks straight at the camera and says, word for word, serious and fair: \"Se um deles não bate com o edital, o menor preço da sala pode ser desclassificado.\""),
'e6':(6,"She says to the camera, word for word, with a discreet warm smile: \"Você confere antes de mandar. E eu passo pra próxima etapa feliz.\""),
}
T={'t3':('[matter-of-fact] Depois eu confiro marca, modelo, quantidade, e prazo de entrega.','norma',['marca','modelo','quantidade','prazo']),
'e5':('A Profício Liciti separa o que o edital exige, e mostra a página.','norma',['edital','página'],4,'eleven_multilingual_v2'),
'f':('[casually] Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. [warmly] Grátis.','norma',['cnpj','grátis'])}
M.roda(C,I,{k:'norma' for k in C if k!='e3'},T,sys.argv[1:])
