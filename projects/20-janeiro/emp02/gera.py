# 15/01 De empresario pra empresario: meu pai nao acreditava
import sys; sys.path.insert(0,'..'); import motor as M
P="The older man with white moustache speaks with a deep, dry, raspy voice. "; F="The young woman speaks with a warm, calm voice. "
I={'p1':'a','f2':'c','p3':'b','f5':'c','p6':'d','f7':'c','p8':'d'}
C={
'p1':(6,P+"Arms crossed, looking down at her, he says, word for word, stubborn: \"Licitação é carta marcada, filha. Já tem dono.\""),
'f2':(4,F+"Looking up at him, half smiling, she says, word for word: \"O senhor já abriu um edital, pai?\""),
'p3':(5,P+"He shrugs, looking at her, and says, word for word: \"Eu não. Nunca precisei abrir pra saber.\""),
'f5':(7,F+"She points at the laptop, looking up at him, and says, word for word: \"Tá tudo escrito aqui: o que pedem, até quando, e como escolhem.\""),
'p6':(4,P+"Eyes on the laptop screen, suspicious, he says, word for word: \"E quem ganhou a última?\""),
'f7':(5,F+"She answers, looking up at him, word for word: \"Também tá publicado. Com o nome e o valor.\""),
'p8':(5,P+"He stares at the screen in silence for one second, then, without looking at her, says, word for word, quietly: \"Me passa os óculos.\" She holds back a smile."),
}
T={'f4':('Eu coloquei o CNPJ da empresa na Profício Licíti. Olha o que apareceu: pintar a quadra do ginásio de Três Coroas. Duzentos e trinta mil reais.','bia',['cnpj','quadra'],4,'eleven_multilingual_v2'),
'f':('[casually] Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. [warmly] Grátis.','bia',['cnpj','grátis'])}
M.roda(C,I,{k:('valdir' if k[0]=='p' else 'bia') for k in C},T,sys.argv[1:])
