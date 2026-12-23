# #9: reforma da unidade da Defensoria em Bataguassu/MS (PNCP 03236066000173-1-000006/2027, pregao, exclusivo ME/EPP, ate 15/02/2027 13h30). Valores da planilha onerada (anexo II), que soma os R$ 76.292,95 do edital.
NUM=9; OUT='Licit_GovCompra09_Reforma_v1.mp4'; FOTO='pintura'; CX=700; VALOR=76293
CARTAO=(('n1','só'),'Quem disputa','só micro e pequena')
CHIPS=[(('n2','bataguassu'),'Bataguassu, Mato Grosso do Sul'),(('n2','reforma'),'Pintura e pequenos reparos'),(('n2','76'),None),(('n2','proposta'),'Proposta até 15/02, 13h30')]
TIT_C='O que tem na obra'; CICLO=('n3','da')
ITN=[('Pintura','52% do valor da obra',39748),('Parte elétrica','luminárias e tomadas',9985),('Portas','aço e madeira',4340),('Revestimento','piso e parede',3771),('Divisória e toldo','gesso acartonado',2773)]
FOCO=[(('n3','pintura'),('n3','40'),0),(('n3','elétrica'),('n3','10'),1),(('n3','portas'),('n3','4',False,2),2)]
ROD_C='Planilha completa anexa ao edital'
def icone(d,i,cx,cy,font):
    F=(36,61,50); C=(120,128,140); L=(168,242,122)
    if i==0: d.rounded_rectangle((cx-36,cy-42,cx+30,cy-12),8,fill=F); d.line((cx+30,cy-27,cx+42,cy-27,cx+42,cy+2,cx,cy+2,cx,cy+14),fill=C,width=7); d.rounded_rectangle((cx-8,cy+12,cx+8,cy+46),6,fill=C)
    if i==1: d.polygon([(cx+10,cy-46),(cx-28,cy+8),(cx-3,cy+8),(cx-10,cy+46),(cx+28,cy-10),(cx+4,cy-10)],fill=(228,178,40))
    if i==2: d.rounded_rectangle((cx-28,cy-46,cx+28,cy+46),4,fill=F); d.rectangle((cx-18,cy-36,cx+18,cy-6),fill=(200,220,228)); d.ellipse((cx+12,cy+4,cx+22,cy+14),fill=L)
    if i==3:
        for a in range(3):
            for b in range(3): d.rectangle((cx-40+a*28,cy-40+b*28,cx-16+a*28,cy-16+b*28),fill=F if (a+b)%2 else C)
    if i==4: d.polygon([(cx-34,cy-34),(cx+34,cy-34),(cx+46,cy-2),(cx-46,cy-2)],fill=F); d.rectangle((cx-34,cy-2,cx-27,cy+44),fill=C); d.rectangle((cx+27,cy-2,cx+34,cy+44),fill=C)
CARDS=[(('n4','registro'),0.0,('n4','quase'),-0.1,'CREA ou CAU','e prova de pintura já feita','197 m² de parede','Termo de referência, p. 16'),(('n4','se'),-0.05,('n4','uma'),-0.1,'Visita ao prédio','se você não puder ir','vale uma declaração','Termo de referência, p. 4 e 15')]
LST=[('Defensoria Pública, Bataguassu/MS','Reforma e pintura','R$ 76.293','até 15/02'),('Prefeitura de Cantagalo/PR','Muro e piso de concreto','R$ 82.049','até 04/02'),('Prefeitura de Caxambu/MG','Reforma de quadra de escola','R$ 47.095','até 28/01')]
FIX={}
