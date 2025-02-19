'''
    Aprimore o desafio anterior, mostrando no final:

        a) A soma de todos os valores pares digitados.
        b) A soma dos valores da terceira coluna.
        c) O maior valor da segunda linha.
'''

from tabulate import tabulate
from random import randint

matriz = [[], [], []]
pares = []
somalinha = 0
somaColuna = 0
total_pares = 0

def par():
    if num % 2 == 0:
        pares.append(num)

def sumColumn(somaColuna):
    for linha in range(0, 3):
        somaColuna += matriz[linha][2]
    return somaColuna

for linha in range(len(matriz)):
    for coluna in range(len(matriz)):
        num = randint(0, 1000)
        #num = float(input(f'Digite um número para [{linha}, {coluna}] da matriz: '))

        if num % 2 == 0:
            total_pares += num

        if len(matriz[0]) <= 2:
            matriz[0].append(num)
            par()

        elif len(matriz[1]) <= 2:
            matriz[1].append(num)
            par()
            somalinha += num

        elif len(matriz[2]) <= 2:
            matriz[2].append(num)
            par()


print('=-=-= MATRÍZ =-=-=')
print(f'{tabulate(matriz, tablefmt="simple_grid")}')

print(f'Conjunto de números pares dentro da matriz: {pares} e a soma deles: {total_pares}')
print(f'A soma dos valores da 3° coluna, é: {sumColumn(somaColuna)}')
print(f'A soma dos valores da segunda linha, é: {somalinha}')
print(f'O maior valor da segunda linhas, é: {max(matriz[1])}')