'''
    Aprimore o desafio anterior, mostrando no final:

        a) A soma de todos os valores pares digitados.
        b) A soma dos valores da terceira coluna.
        c) O maior valor da segunda linha.
'''

from tabulate import tabulate  # Para formatar e exibir a matriz como tabela.
from random import randint  # Para gerar números aleatórios.

# Inicializa a matriz 3x3 como listas vazias.
matriz = [[], [], []]

# Listas e variáveis auxiliares.
pares = []  # Para armazenar todos os números pares.
soma_terceira_coluna = 0  # Soma dos elementos da terceira coluna.
soma_segunda_linha = 0  # Soma dos elementos da segunda linha.
soma_pares = 0  # Soma total dos números pares.

# Preenche a matriz com números aleatórios e realiza cálculos.
for linha in range(3):
    for coluna in range(3):
        num = randint(0, 1000)  # Gera um número aleatório entre 0 e 1000.
        matriz[linha].append(num)  # Adiciona o número à matriz.

        if num % 2 == 0:  # Verifica se o número é par.
            soma_pares += num
            pares.append(num)

        if coluna == 2:  # Verifica se está na terceira coluna.
            soma_terceira_coluna += num

    if linha == 1:  # Verifica se está na segunda linha.
        soma_segunda_linha += sum(matriz[linha])

# Calcula o maior valor da segunda linha.
maior_valor_segunda_linha = max(matriz[1])

# Exibe a matriz formatada.
print('=-=-= MATRIZ =-=-=')
print(tabulate(matriz, tablefmt="simple_grid"))

# Exibe os resultados finais.
print(f"Conjunto de números pares: {pares}")
print(f"Soma de todos os números pares: {soma_pares}")
print(f"Soma dos valores da terceira coluna: {soma_terceira_coluna}")
print(f"Maior valor da segunda linha: {maior_valor_segunda_linha}")
