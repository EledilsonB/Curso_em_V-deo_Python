'''
    Crie um programa que crie uma matriz de dimensão 3x3 e preencha com valores lidos pelo teclado.
    No final, mostre a matriz na tela, com a formatação correta.
'''



from random import randint
matriz = [[], [], []]

for linha in range(0, 3):
    for coluna in range(0, 3):
        #numeros = int(input(f'Digite o número da matriz para [{linha}, {coluna}]: '))
        numeros = randint(0, 333)

        if len(matriz[0]) <= 2:
            matriz[0].append(numeros)
        elif len(matriz[1]) <= 2 and len(matriz[0]) >= 2:
            matriz[1].append(numeros)
        elif len(matriz[1]) >= 2 and len(matriz[2]) <= 2:
            matriz[2].append(numeros)

def estruturando_matriz():
    for l in range(0, 3):
        for c in range(0, 3):
            print(f'[{matriz[l][c]:^5}]', end=' ')
        print()

estruturando_matriz()

