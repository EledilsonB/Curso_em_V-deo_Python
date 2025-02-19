'''
    Melhore o jogo do desafio 028 onde o computador vai "pensar" em um n´pumero entre 0 e 10.
    Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram necessário para vencer.
'''

import random
from time import sleep

pc = random.randint(0, 10)
print('-=-'*20)
t = 0
digitado = 0

while digitado != pc:
    t += 1
    digitado = int(input('Digite um número de 0 à 10:  '))
    if t >= 1 and digitado != pc:
        sleep(1)
        if digitado > pc:
            print('Menor...')
        elif digitado < pc:
            print('Maior...')
        print('\033[31m Tente novamente! 😉\033[0m')



print('-=-'*20)
print('\033[32m Parabéns!\n Você acertou!!!\033[0m')
print(f'\033[1m O total de tentativas foi: {t}\033[0m')
print('-=-'*20)
