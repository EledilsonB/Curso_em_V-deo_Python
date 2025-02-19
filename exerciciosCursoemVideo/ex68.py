'''
    Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador perder
    mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.
'''

import random

print('---'*20)
print('- Vamos jogar Par ou Ímpar -')
print('---'*20)

vic = 0
summ = 0
option = 'p'

while (summ % 2 == 0) and option == 'p' or (summ % 2 != 0) and option == 'i':
    player = int(input('Digite um número para iniciar o jogo:  '))
    option = str(input('Você quer PAR ou ÍMPAR [P/I]?\n')).lower().strip()
    pc = random.randint(0, 10)
    summ = pc + player

    if summ % 2 == 0:
        if option == 'p':
            print(f'Você venceu!')
            print(f'Você jogou {player} e PC jogou {pc}, deu {summ} que é PAR.')
            vic += 1
            print('-=-'*20)
        else:
            print(f'Você perdeu!')
            print(f'Você jogou {player} e PC jogou {pc}, deu {summ} que é PAR.')
    elif summ % 2 != 0:
        if option == 'i':
            print(f'Você venceu!')
            print(f'Você jogou {player} e PC jogou {pc}, deu {summ} que é ÍMPAR.')
            vic += 1
            print('-=-'*20)
        else:
            print(f'Você perdeu!')
            print(f'Você jogou {player} e PC jogou {pc}, deu {summ} que é ÍMPAR.')

print(f'Você teve {vic} vitórias consecutivas!')