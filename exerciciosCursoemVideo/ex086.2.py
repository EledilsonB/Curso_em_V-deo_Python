from tabulate import tabulate
from random import randint

count = 0
matriz = [[], [], []]

def criateMatriz(number):
    if len(matriz[0]) <= 2:
        matriz[0].append(number)
    elif len(matriz[1]) <= 2 and len(matriz[0]) >= 2:
        matriz[1].append(number)
    elif len(matriz[2]) <= 2 and len(matriz[1]) >= 2:
        matriz[2].append(number)

while count < 9:
    count += 1
    number = randint(0, 333)
    #number = int(input(f'Digite o {count} número da matriz: '))
    criateMatriz(number)


table = tabulate(matriz, tablefmt="simple_grid")
print('=-=-= Matriz =-=-=')
print(table)
