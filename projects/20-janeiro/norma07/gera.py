import sys; sys.path.insert(0,'..'); import motor as M
I={'e1':'a','e2':'b','e5':'c','e7':'d'}; LK="Keep the room dark and the rain on the window. "
C={'e1':(5,LK+"She looks at the monitor, exhales, looks up at the camera and says, word for word, low and disappointed: \"Abri a sessão às nove. Ninguém apareceu.\""),
'e2':(6,LK+"She says to the camera, word for word, sober: \"Nenhuma proposta. E a creche continua com goteira.\" She presses her lips together."),
'e5':(6,LK+"She says to the camera, word for word, dry, one eyebrow going up: \"E sabe o que eu escuto depois? Eu nem fiquei sabendo.\" She holds the look."),
'e7':(6,LK+"She closes the raincoat with one hand and says to the camera, word for word, with a small hopeful smile: \"A próxima eu abro na semana que vem. Vê se aparece.\"")}
T={'t3':('[matter-of-fact] Quando isso acontece, a licitação é declarada deserta.','norma',['deserta']),
't4':('[matter-of-fact] Aí a prefeitura publica de novo. Ou contrata direto, nas mesmas condições do edital.','norma',['publica','direto','edital'])}
M.roda(C,I,{k:'norma' for k in C},T,sys.argv[1:])
