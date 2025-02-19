'''
    Faça um programa que tenha uma lista chamada números e duas funções chamada sorteia() e somaPar().
    A primeira função vai sortear 5 números e vai colocá-los dentro da lista e a segunda função vai mostrar a
    soma entre todos os valores PARES sorteados pela função anterior.
'''


from random import randint

def sorteia():
    numeros_aleatorios = []
    nums_dig = int(input('Digite a quantidade de núemeros que deseja gerar: '))
    for n in range(nums_dig):
        numero = randint(1, 100)
        numeros_aleatorios.append(numero)




print(sorteia())

