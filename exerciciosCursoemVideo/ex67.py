'''
    Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário.
    O programa será interrompido quando o número solicitado for negativo.
'''

n = int(input('Digite um número positivo para a tabuada: '))
mult = 0

if n >= 0:
    while mult <= 10:
        res = mult * n
        print(f'{mult} x {n} = {res}')
        mult += 1
        if mult > 10:
            n = int(input('Digite outro número positivo para a tabuada: '))
            mult = 0
        if n < 0:
            print('Encerrando tabuada...')
            break
            


