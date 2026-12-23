# #8: avaliacao de imoveis, Policia Cientifica de SC (PNCP 82951351000142-1-000839/2026, pregao 0869/2026, SRP, exclusivo ME/EPP, menor preco por item, ate 25/01/2027 13h15).
# O edital fala so em "empresa especializada" com registro (p. 1, 3 e 13); "profissional autonomo" aparece apenas no resumo do PNCP, por isso o video nao diz que autonomo disputa.
NUM=8; OUT='Licit_GovCompra08_Avaliacao_v1.mp4'; FOTO='laudo'; CX=700; VALOR=153752
CARTAO=(('n1','empresa'),'Quem disputa','só micro e pequena')
CHIPS=[(('n2','santa'),'Santa Catarina'),(('n2','avaliação'),'Laudo de avaliação de imóvel'),(('n2','153'),None),(('n2','proposta'),'Proposta até 25/01, 13h15')]
TIT_C='11 regiões, disputa separada'; CICLO=('n3','uma')
ITN=[('Norte e Nordeste','até 12 laudos',25625),('Região de Lages','até 9 laudos',19219),('Contestado','até 12 laudos',25625),('Vale Europeu','até 6 laudos',12813),('Chapecó','até 3 laudos',6406)]
FOCO=[(('n3','lages'),('n3','19'),1),(('n3','contestado'),('n3','25'),2)]
ROD_C='e mais 6 regiões no edital'
def icone(d,i,cx,cy,font): d.text((cx,cy),['12','9','12','6','3'][i],font=font(58,700),fill=(36,61,50),anchor='mm')
CARDS=[(('n4','registro'),0.0,('n4','atestado'),-0.1,'CREA ou CAU','registro da empresa no conselho','e 1 atestado','Edital, p. 13'),(('n4','dois'),-0.1,('n4','já'),-0.1,'2 laudos','de imóvel urbano, com ART ou RRT','que você já fez','Edital, p. 13')]
LST=[('Polícia Científica de Santa Catarina','Avaliação de imóveis','R$ 153.752','até 25/01'),('USP, São Paulo/SP','Avaliação e projeto de elevadores','R$ 169.498','até 11/02'),('Conab, Cachoeiro de Itapemirim/ES','Projeto e obra de calçada','R$ 437.327','até 28/01')]
FIX={'imóveis,':'imóveis.'}
