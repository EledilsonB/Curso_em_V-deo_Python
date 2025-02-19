'''
    Crie um programa que gerencie o aproveitamento de um jogador de futbol.
    O programa vai ler o nome do jogador e quantas partidas ele jogou. Depois vai ler a
    quantidade de gols feitos em cada partida. No final, tudo isso será guardado em um
    dicionário, incluindo o total de gols feitos durante o campeonato.
'''


dados_jogador = dict()

nome_jogador = str(input('Digite o nome do jogador: ')).title().strip()
dados_jogador['nome_jogador'] = nome_jogador
dados_jogador['qtd_partidas'] = int(input('Quantas partidas ele jogou?  '))
dados_jogador['gols'] = list()
total_gols = 0

for partidas in range(dados_jogador['qtd_partidas']):
    gols = int(input(f'Quantos gols {nome_jogador} fez na {partidas+1}ª: '))
    dados_jogador['gols'].append(gols)
    total_gols += gols
    dados_jogador['Total gols'] = total_gols

print('#'*30)
print(dados_jogador)
print('-='*30)
for dados, valor in dados_jogador.items():
    print(f'{dados} -> {valor}')
print('-='*30)
print(f'O jogador {nome_jogador} jogou {dados_jogador['qtd_partidas']} partidas.')
for gol in range(dados_jogador['qtd_partidas']):
    print(f'Na partida {gol+1} ele fez {dados_jogador['gols'][gol]} gols.')
print('#'*30)
