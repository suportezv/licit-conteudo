# #10: cama, mesa e banho, Limeira/SP (PNCP 45132495000140-1-000936/2026, pregao 233/2026, edital 351/2026, SRP, menor preco unitario, ampla concorrencia, ate 15/02/2027 9h30).
NUM=10; OUT='Licit_GovCompra10_CamaMesaBanho_v1.mp4'; FOTO='enxoval'; CX=700; VALOR=216149
CARTAO=(('n1','prefeitura'),'Limeira/SP','edital aberto')
CHIPS=[(('n2','limeira'),'Limeira, São Paulo'),(('n2','cama'),'Cama, mesa e banho'),(('n2','216'),None),(('n2','proposta'),'Proposta até 15/02, 9h30')]
TIT_C='12 itens, disputa separada'; CICLO=('n3','um')
ITN=[('Edredom','250 unidades',37475),('Colchão de solteiro','100 unidades',35000),('Toalha de banho','360 unidades',18706),('Jogo de lençol','250 unidades',25750),('Travesseiro','220 unidades',9900)]
FOCO=[(('n3','duzentos'),('n3','37'),0),(('n3','cem'),('n3','35'),1),(('n3','trezentas'),('n3','18'),2)]
ROD_C='e mais 7 itens no edital'
def icone(d,i,cx,cy,font):
    F=(36,61,50); C=(170,178,190); L=(168,242,122); G=(16,18,24)
    if i==0:
        for a in range(3): d.rounded_rectangle((cx-44+a*3,cy+18-a*28,cx+44-a*3,cy+42-a*28),12,fill=[F,(90,130,108),L][a],outline=F,width=3)
    if i==1: d.rounded_rectangle((cx-48,cy-14,cx+48,cy+24),12,fill=C); d.rounded_rectangle((cx-44,cy-32,cx-8,cy-12),9,fill=F); d.rectangle((cx-40,cy+24,cx-32,cy+38),fill=G); d.rectangle((cx+32,cy+24,cx+40,cy+38),fill=G)
    if i==2: d.line((cx-46,cy-36,cx+46,cy-36),fill=C,width=7); d.rectangle((cx-28,cy-38,cx+28,cy+42),fill=F); d.rectangle((cx-28,cy+16,cx+28,cy+25),fill=L)
    if i==3: d.rounded_rectangle((cx-40,cy-30,cx+40,cy+36),8,fill=(90,130,108)); d.polygon([(cx-40,cy-30),(cx+40,cy-30),(cx+40,cy+8)],fill=F)
    if i==4: d.rounded_rectangle((cx-46,cy-28,cx+46,cy+28),24,fill=C); d.arc((cx-30,cy-14,cx+30,cy+34),200,340,fill=F,width=4)
CARDS=[(('n4','atestado'),-0.1,('n4','sem'),-0.1,'1 atestado','de venda parecida que você já fez','sem quantidade mínima','Edital, p. 16 e 17'),(('n4','amostra'),-0.25,('n4','sete'),-0.1,'1 amostra','de quem ficar em 1º no item','7 dias úteis','Edital, p. 5')]
LST=[('Prefeitura de Limeira/SP','Cama, mesa e banho','R$ 216.149','até 15/02'),('Polícia Militar, Campinas/SP','Geladeira, fogão e lavadora','R$ 104.804','até 01/02'),('Prefeitura de Itapetininga/SP','Brinquedo pedagógico','R$ 653.380','até 02/02')]
FIX={'produto':'produto,'}
