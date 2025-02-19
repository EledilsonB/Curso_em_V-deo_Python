# Escreva um programa que faça o computador "pensar" me um núemero inteiro entre 0 e 5 e peça
# para o usuário tentar descobrir qual foi o escolhido pelo computador.
# O programa deverá escrever na tela se o usuário venceu ou não.

import random
from time import sleep

num = random.randint(0, 5)

print('-=-'*20)
print('Vou pensar em um número de 0 à 5, tente adivinhar!!!')
print('-=-'*20)

digitado = int(input('Digite um número inteiro de 0 à 5: \n'))
print('PROCESSANDO...')
sleep(2)

if num == digitado:
    print('Você é um vidente!!!')
elif digitado > 5:
    print('Digite um número entre 0 e 5!!!')
else:
    print('Tente novamente 😉')
    print(f'O número era: {num}')
