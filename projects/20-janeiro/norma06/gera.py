# 13/01 Dona Norma: nao adianta me ligar (corredor)
import sys; sys.path.insert(0,'..'); import motor as M
I={'e1':'a','e2':'b','e5':'c','e7':'d'}
C={
'e1':(7,"The phone in her hand vibrates; she glances at it, then looks at the camera and says, word for word, dry and tired: \"É o terceiro fornecedor que me liga hoje. E a sessão tá aberta.\""),
'e2':(7,"She says to the camera, word for word, firm and fair: \"Eu não vou atender. O que eu respondo pra um, eu tenho que responder pra todos.\""),
'e5':(7,"She says to the camera, word for word, with dry humour, one eyebrow raised: \"Ontem um me ligou pra saber qual certidão faltava. Tava na página doze.\" After the line she only holds the look."),
'e7':(6,"She says to the camera, word for word, relaxed: \"Aí você não precisa me ligar. E eu consigo tomar o meu café.\" Then she takes a small sip."),
}
T={'t3':('[matter-of-fact] Durante a sessão, a conversa é no chat do sistema. Fica escrito, e todo mundo lê.','norma',['chat','lê']),
't4':('[matter-of-fact] Dúvida sobre o edital é antes: até três dias úteis antes da abertura.','norma',['edital','abertura']),
't6':('Na Profício Licíti, você pergunta pro edital, e a resposta vem com a página.','norma',['edital','página'],4,'eleven_multilingual_v2')}
M.roda(C,I,{k:'norma' for k in C},T,sys.argv[1:])
