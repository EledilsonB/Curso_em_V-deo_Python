'''
    Faça um programa que tenha uma função chamda maior(), que receba vários parâmetros com valores inteiros.
    Seu programa tem que analisar todos os valores e dizer qual é o maior.
'''

def maior(*numeros):
    return max(numeros)


lista_nums = list()
opc = str(input('Deseja analisar entre uma lista de valores, qual o maior [S/N]?\n')).upper().strip()[0]

while True:
    if opc not in 'NS':
        print('Opção inválido!')
        opc = str(input('Deseja analisar entre uma lista de valores, qual o maior [S/N]?\n')).upper().strip()[0]
        if opc == 'N':
            break
    if opc == 'N':
        break
    elif opc == 'S':
        qtd_nums = int(input('Quantos números deseja analisar: '))
        n = 0
        while n < qtd_nums:
            n += 1
            numero = float(input(f'Passe um número para analise:  '))
            lista_nums.append(numero)
        break

print(maior(lista_nums))

