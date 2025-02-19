'''
    Crie uma tupla preenchida com os 20 primeiros colocados da tabela do Campeonato Brasileiro de Futebol,
    na ordem de colocação. Depois mostre:

        a) Apenas os 5 primeiros colocados.
        b) Os últimos 4 colocados da tabela.
        c) Uma lista com os times em ordem alfabética.
        d) Em que posição na tabela está o time da Chapecoense
'''


tabela_CBF = ('Palmeiras','Santos','Vasco da Gama','Grêmio','Flamengo','Corinthians','Internacional','Cruzeiro',
	'São Paulo','Atlético Mineiro','Botafogo','Fluminense','Coritiba','Bahia','Goiás','Guarani','Sport','Portuguesa',
    'Atlético Paranaênce','Vitória')

#tabela_list = list(tabela_CBF)
#tabela_sep = ' '.join(tabela_list).split(' ', 3)
#print(tabela_sep)

elem = 0
while elem < len(tabela_CBF):
    for indice in tabela_CBF:
        tabela_CBF.split()
        print(elem)
    elem += 1


prim5coloc = tabela_CBF[:5]
ult4coloc = tabela_CBF[17:]
table_order = sorted(tabela_CBF)

print('Segue os nomes dos times da tabela em ordem de colocação:')
print(tabela_CBF)
print(f'Os 5 primeiros colocados, são: {prim5coloc}')
print(f'Os últimos quatro colocados, são: {ult4coloc}\n')
print('Segue os nomes dos times da tabela em ordem alfabética:')
print(str(table_order))

posi = str(input('Digite o time desejado: ')).capitalize().strip()
ind = tabela_CBF.index(posi)
print((ind + 1),'° posição')

print(tabela_CBF[2])