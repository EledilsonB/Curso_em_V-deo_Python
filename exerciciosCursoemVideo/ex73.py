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

print('=-='* 40)
print(f'Segue a Tabela do Campeonato Brasileiro de Futebol em ordem de colocação:\n{tabela_CBF}')
print('=-='*40)
print(f'Os 5 primeiros colocados:\n{tabela_CBF[:5]}')
print('=-='*40)
print(f'Os 4 últimos colocados:\n{tabela_CBF[-4:]}')
print('=-='*40)
print(f'Segue a Tabela do Campeonato Brasileiro de Futebol em ordem de alfabética:\n{sorted(tabela_CBF)}')
print('=-='*40)
print(f'O {tabela_CBF[2]} está na {tabela_CBF.index("Vasco da Gama") + 1}° posição')