'''
    Crie uma tupla preenchida com os 20 primeiros colocados da tabela do Campeonato Brasileiro de Futebol,
    na ordem de colocação. Depois mostre:

        a) Apenas os 5 primeiros colocados.
        b) Os últimos 4 colocados da tabela.
        c) Uma lista com os times em ordem alfabética.
        d) Em que posição na tabela está o time da Chapecoense
'''

import requests
import json

tabela_CBF = requests.get('https://api.api-futebol.com.br/v1/campeonatos/2/tabela')
tabela_CBF = tabela_CBF.json()
#pos_name = tabela_CBF["posicao"]
print(tabela_CBF)