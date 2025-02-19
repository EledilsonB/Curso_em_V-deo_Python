'''
    Crie um programa que leia dois valores e mostre um menu na tela:

    [1] somar
    [2] multiplicar
    [3] maior
    [4] novos números
    [5] sair do programa

    Seu programa deverá realizar a operação selecionada em cada caso.
'''

pnum = float(input('Digite um número:  '))
snum = float(input('Digite outro número:  '))
opcao = 0
res = 0
maior = 0

while opcao != 5:
    opcao = int(input('''
        [1] Somar
        [2] Multiplicar
        [3] Maior
        [4] Novos números
        [5] Sair do programa
        \n'''))

    if opcao == 1:
        res = pnum + snum
        print(f'O resultado da soma de {pnum} + {snum} = {res}')
    elif opcao == 2:
        res = pnum * snum
        print(f'O resultado da múltiplicação de {pnum} X {snum} = {res}')
    elif opcao == 3:
        if pnum > snum:
            maior = pnum
        else:
            maior = snum
        print(f'O maior número entre {pnum} e {snum} é: {maior}')
    elif opcao == 4:
        pnum = float(input('Digite um número:  '))
        snum = float(input('Digite outro número:  '))
    else:
        print('\033[31m Opção inválida!\n Digite novamente!!!\033[0m')