# Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.

num = int(input('Digite um valor para verificar se ele é primo: \n'))
tot = 0

for cont in range(1, num + 1):
    if num % cont == 0:
        print('\033[33m', end=' ')
        tot += 1
    else:
        print('\033[31m', end=' ')
    print(f'{cont}', end=' ')

print(f'\n\033[m O número {num}, foi divisível {tot} vezes.')

if tot == 2:
    print('E por isso ele É PRIMO!')
else:
    print('E por isso ele NÃO É PRIMO!')