'''
    Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios. Guarde esses resultados
    em um dicionário. No final, coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número
    no dado.

    # Passo 1: input para jogador liber a jogada. ✔️
    # Passo 2: gerar número aleatório quando jogador liberar. ✔️
        - Se não liberar, valor atribuido é 0.✔️
    # Passo 3: colocar valores no dicionário. ✔️
    # Passo 4: Transformar itens do dicionário para uma lista ordenada.
    # Criar um loop para exibir a lista com o par, nome e número ordenados na tela

'''

import random
from time import sleep
from operator import itemgetter

resultado_jogo = {
    'jogador1': random.randint(1, 6),
    'jogador2': random.randint(1, 6),
    'jogador3': random.randint(1, 6),
    'jogador4': random.randint(1, 6)
}

print('Valores sorteados:')
for j, n in resultado_jogo.items():
    print(f'O {j} tirou {n} no dado!')
    sleep(1)

ranking = sorted(resultado_jogo.items(), key=itemgetter(1), reverse=True)
print()
print('=-'*30)
print('Ranking dos ganhadores:')
print('=-'*30)
for i, resultado in enumerate(ranking):
    print(f'{i+1}° lugar: {resultado[0]} com {resultado[1]}')
    sleep(1)