import sys; sys.path.insert(0,'..'); import motor as M
I={'e1':'a','e2':'b','e4':'c','e7':'d'}
C={'e1':(7,"She looks around the courtyard, then at the camera, and says, word for word, quietly proud: \"Essa escola eu só conhecia no papel. Hoje eu vim ver de perto.\""),
'e2':(7,"She says to the camera, word for word, warm: \"Quem reformou foi uma empresa pequena. Era a primeira licitação dela.\""),
'e4':(6,"Her hand stays on the wall. She says to the camera, word for word, firm with a dry half smile: \"Eu não escolhi essa empresa. Quem escolheu foi a regra.\""),
'e7':(6,"She looks at the building for a moment, then at the camera, and says, word for word, softly: \"É pra isso aqui que serve aquela papelada toda.\" She smiles.")}
T={'t3':('[warmly] Ela leu o edital inteiro, fez a conta antes do lance e mandou todos os documentos em dia.','norma',['edital','conta','documentos']),
't5':('[warmly] E o atestado dessa obra já serve pra ela disputar a próxima.','norma',['atestado','próxima'])}
M.roda(C,I,{k:'norma' for k in C},T,sys.argv[1:])
