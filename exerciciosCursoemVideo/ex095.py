'''
    Aprimore o exercício 93 para que ele funcione com vários jogadores, incluindo um sistema de detalhes de
    aproveitamento de cada jogador.
'''

dados_jogador = dict()
time = list()
partida = list()

while True:
    dados_jogador.clear()
    dados_jogador["Nome"] = str(input('Digite o nome do jogador: ')).title().strip()
    total_partidas = int(input(f'Quantas partidas {dados_jogador["Nome"]} jogou?\n'))
    for c in range(0, total_partidas):
        partida.append(int(input(f'Quantos gols fez na {c+1}ª: ')))
    dados_jogador['gols'] = partida[:]
    dados_jogador['total'] = sum(partida)
    time.append(dados_jogador.copy())
    partida = list()
    while True:
        continuar = str(input('Deseja continuar [S/N]?\n')).upper().strip()[0]
        if continuar in 'SN':
            break
        print('ERROR! Responda somente "S" ou "N".')
    if continuar == 'N':
        break

print('-='*30)
print('cód ', end='')
for i in time[0].keys():
    print(f'{i:<15}', end=' ')
print()
print('-'*40)

for i, v in enumerate(time):
    print(f'{i:>3}', end='')
    for d in v.values():
        print(f' {str(d):<15}', end='')
    print()
print('-'*40)

while True:
    busca = int(input('Mostrar dados de qual jogador? (999 para parar)\n'))
    if busca == 999:
        break
    if busca >= len(time):
        print(f'ERROR! Não existe jogador com código {busca}!')
    else:
        print(f' -- LEVANTAMENTO DO JOGADOR {time[busca]['Nome']}:')
        for i, g in enumerate(time[busca]['gols']):
            print(f'     No jogo {i+1} fez {g} gols.')
    print('-'*40)
print(' <<< VOLTE SEMPRE >>> ')

