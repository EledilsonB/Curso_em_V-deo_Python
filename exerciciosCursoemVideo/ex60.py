# Faça um programa que leia um número qualquer e mostre o seu fatorial.

num = int(input('Digite um número para o calculo do fatorial: '))
cont = num
mult = 1
print(f'{num}! = ', end='')

while cont > 0:
    if cont > 1:
        print(f'\033[32m{cont}\033[0m', end=' ')
        print('\033[32mx ', end='')
    else:
        print(f'{cont} = ', end='')
    mult *= cont
    cont -= 1
 
print(f'\033[33m{mult}\033[0m')
