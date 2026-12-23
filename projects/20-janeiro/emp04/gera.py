import sys; sys.path.insert(0,'..'); import motor as M
L="The woman with the hair bun speaks with a clear, lively, direct voice. "; N="The man in the dark green polo speaks with a warm, slightly husky, laid-back baritone. "
I={'l1':'b','n2':'c','l3':'b','n5':'c','l6':'b','n8':'c'}
C={'l1':(7,L+"Laughing at herself, looking at him, she says, word for word: \"Minha funcionária saiu na sexta. Na segunda, eu descobri que eu não sabia nada da minha empresa.\""),
'n2':(4,N+"Frowning, curious, he says, word for word: \"Ué, ela levou alguma coisa?\""),
'l3':(5,L+"Shaking her head, she says, word for word: \"Não levou nada. É que só ela sabia onde estava tudo.\""),
'n5':(4,N+"He leans in and says, word for word: \"E aí, perdeu a licitação?\""),
'l6':(8,L+"Serious and honest, she says, word for word: \"Perdi. E a culpa não foi dela. Fui eu que deixei tudo na cabeça de uma pessoa só.\""),
'n8':(6,N+"He looks away, scratches his chin and says, word for word, deadpan: \"Lá na minha, quem sabe de tudo sou eu. E eu ando esquecendo.\"")}
T={'t4':('A certidão estava no e-mail dela. O contrato social, numa pasta. O atestado, ninguém achou. [exhales] E a proposta era pra quarta!','lu',['certidão','contrato','atestado','quarta']),
'f':('[casually] Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. [warmly] Grátis.','lu',['cnpj','grátis'])}
M.roda(C,I,{k:('lu' if k[0]=='l' else 'nando') for k in C},T,sys.argv[1:])
