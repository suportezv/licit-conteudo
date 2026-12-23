import sys; sys.path.insert(0,'..'); import motor as M
J="The older man with grey moustache speaks with a deep, gravelly, slow and dry voice. "; R="The young man with round glasses speaks with a light, quick, friendly voice. "
I={'j1':'b','r2':'c','j3':'b','r5':'c','j6':'a','j8':'b'}
C={'j1':(6,J+"Looking at the ground, then at the younger man, he says, word for word: \"A pior coisa que já me aconteceu foi ganhar uma licitação.\""),
'r2':(5,R+"Surprised, half laughing, he says, word for word: \"Ué, mas não é pra ganhar que a gente entra?\""),
'j3':(5,J+"He shakes his head slowly and says, word for word: \"Eu li o valor. Não li o prazo.\" He takes a sip of coffee."),
'r5':(4,R+"Worried, he says, word for word: \"E como é que o senhor não quebrou?\""),
'j6':(6,J+"The older man pats the truck bed with one hand and says, word for word, deadpan: \"Vendi a caminhonete. Essa aqui eu comprei depois.\" The young man laughs silently."),
'j8':(6,J+"He raises the cup slightly and says, word for word, with a hint of a smile: \"Agora eu leio o prazo primeiro. O valor eu leio depois.\"")}
T={'t4':('Era obra de um ano pra entregar em seis meses. [sighs] Contratei gente, aluguei máquina, e o dinheiro só entrava depois de cada medição.','jorge',['meses','máquina','medição']),
'f':('[casually] Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. [warmly] Grátis.','rafael',['cnpj','grátis'])}
M.roda(C,I,{k:('jorge' if k[0]=='j' else 'rafael') for k in C},T,sys.argv[1:])
