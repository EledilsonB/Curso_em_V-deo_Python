'''
    Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista.
    No final, mostre:

        a) Quantas pessoas foram cadastradas.
        b) Uma listagem com as pessoas mais pesadas.
        c) Uma listagem com as pessoas mais leves.
'''

# ler nome e peso
# guardar em uma lista

maior_peso = menor_peso = 0
qtd_pessoas = 0
resposta = str()
pessoas = []
nome_peso = []

while resposta != 'n':
    nome_peso.append(str(input('Digite o nome da pessos: ')))
    nome_peso.append(float(input('Digite o peso da pessoa [Kg]: ')))
    qtd_pessoas += 1

    if len(pessoas) == 0:
        menor_peso = nome_peso[1]
    else:
        if nome_peso[1] > maior_peso:
            maior_peso = nome_peso[1]
        elif nome_peso[1] < menor_peso:
            menor_peso = nome_peso[1]

    pessoas.append(nome_peso[:])
    nome_peso.clear()

    resposta = str(input('Deseja continuar?\n'))[0].lower().strip()
    while resposta not in 'ns':
        resposta = str(input('Deseja continuar?\n'))[0].lower().strip()

print(f'TOTAL DE PESSOAS CADASTRADAS: {qtd_pessoas}')

print(f'Menor peso: {menor_peso}, de', end=' ')
for p in pessoas:
    if p[1] == menor_peso:
        print(f'{p[0]}')

print()
print(f'Maior peso: {maior_peso} de', end=' ')
for p in pessoas:
    if p[1] == maior_peso:
        print(f'{p[0]}')

