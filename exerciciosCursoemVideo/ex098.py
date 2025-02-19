'''
    Faça um programa que tenha uma função chamada contador(), que receba 3 parâmetros:
     início, fim e passo, e realize a contagem.

    Seu programa tem que realizar 3 contagens através da função criada:

        a) De 1 à 10, de 1 em 1.
        b) De 10 à 0, de 2 em 2.
        c) Uma contagem personalizada.
'''

from time import sleep

def contador(opc):
    if opc == 1:
        inicio = int(input('Digite o valor inicial:  '))
        fim = int(input('Digite o valor final:  '))
        passo = int(input('Digite os passos:  '))
        if inicio > fim and passo > 0:
            passo = -passo
        else:
            if inicio > fim and passo == 0:
                passo = -1
            elif passo == 0:
                passo = 1

        personalizada = list(range(inicio, fim, passo))
        lista.append(personalizada)
        exibindo(personalizada)
    elif opc == 2:
        doisEmDois = list(range(10, -2, -2))
        lista.append(doisEmDois)
        exibindo(doisEmDois)
    elif opc == 3:
        crescente = list(range(1, 11, 1))
        lista.append(crescente)
        exibindo(crescente)



def exibindo(lista):
    print('-='*30)
    for i in lista:
        print(i, end=', ')
        sleep(.5)
    print('Fim!')
    print('=-'*30)


lista = list()

print('''
    1) Uma contagem personalizada.
    2) De 10 à 0, de 2 em 2.
    3) De 1 à 10, de 1 em 1.
''')
opc = int(input('Digite a opção desejada:  '))
while opc not in [1, 2, 3]:
    opc = int(input('Digite a opção desejada:  '))

contador(opc)

