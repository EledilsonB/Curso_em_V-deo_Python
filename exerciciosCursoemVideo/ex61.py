'''
        Refaça o desafio 51, lendo o primeiro termo e a razão de uma PA, mostrando os 10 primeiros termos
    da progressão usando a estrutura while.'
'''

from time import sleep

primeT = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))
decimo = primeT + 10 * razao

sleep(.5)
print('Carregando PA, aguarde!')
sleep(1)

while primeT < decimo:
    print(primeT, end='  ')
    primeT += razao

