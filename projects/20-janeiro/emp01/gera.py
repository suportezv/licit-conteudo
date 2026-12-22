# 08/01 De empresario pra empresario: eu so sabia depois
import sys; sys.path.insert(0,'..'); import motor as M
H="The man in the dark green polo speaks with a warm, slightly husky voice. "; W="The woman in the navy apron speaks with a clear, quick, curious voice. "
A='../../18-direcao-janeiro/empresarios'
I={'h1':'b','w2':'c','h3':A,'w4':'c','h5':'b','w7':'c','h8':'d'}
C={
'h1':(6,H+"Looking at the woman, telling a story, he says, word for word: \"Sabe a escola aqui da rua? Trocaram todos os aparelhos de ar-condicionado.\""),
'w2':(4,W+"Looking at the man, she says, word for word, interested: \"E foi você que instalou?\""),
'h3':(6,H+"He shakes his head laughing at himself, looking at the woman, and says, word for word: \"Que nada. Eu soube quando vi o caminhão do concorrente descarregando.\""),
'w4':(4,W+"She lowers the cup, surprised, looking at the man, and says, word for word: \"Mas ninguém avisa?\""),
'h5':(7,H+"He gets more serious, looking at the woman, and says, word for word: \"Tava publicado fazia semanas. Eu é que não tinha tempo de procurar.\""),
'w7':(4,W+"She looks at the man, half teasing, and says, word for word: \"E pra marcenaria, será que tem?\""),
'h8':(5,H+"He smiles, eyes on the phone, and says, word for word: \"Vamos ver.\" Then he tilts the phone toward her, she raises both eyebrows, pleasantly surprised, and looks at him. Nobody says anything else."),
}
T={'h6':('Agora eu coloquei o CNPJ na Profício Liciti, e vejo o que tá aberto pra minha empresa.','nando',['cnpj','empresa'],4,'eleven_multilingual_v2'),
'f':('[casually] Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. [warmly] Grátis.','nando',['cnpj','grátis'])}
M.roda(C,I,{k:('nando' if k[0]=='h' else 'lu') for k in C},T,sys.argv[1:])
