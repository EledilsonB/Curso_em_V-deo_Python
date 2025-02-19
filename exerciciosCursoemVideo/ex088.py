'''
    Faça um programa que ajude um jogador da mega sena a criar palpites.
    O programa vai perguntar quantos jogos serão gerados e vai sortear 6 números entre 1 e 60
    para cada jogo, cadastrando tudo em uma lista composta.
'''

from random import randint
from time import sleep

qtd_jogos = int(input('Quantos jogos deseja gerar?\n '))
nums_gerados = []

for jogo in range(qtd_jogos):
    nums = []
    nums_gerados.append(nums)
    for j in range(0, 6):
        aleatorio = randint(1, 60)
        if aleatorio not in nums:
            nums.append(aleatorio)



print('='*35)
print('='*9, ' LISTA DE JOGOS', '='*9)
print('='*35)

total_jogos = len(nums_gerados)
c = 0
for n in range(total_jogos):
    c += 1
    print(f' Jogo {c}: {sorted(nums_gerados[n])}\n')
    sleep(.6)

print('-=-=-=-=-= BOM JOGO! =-=-=-=-=-')


