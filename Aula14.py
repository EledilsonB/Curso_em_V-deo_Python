'''
    A estrutura de repetição "while" é utilizada quando não se tem um limite pré definido na condição.
    A estrutura de repetição com teste lógico.
'''

# teste
c = 0
par = impar = 0
num = 1
while num != 0:
    c += 1
    num = int(input('Digite um número: '))
    if num != 0:
        if num % 2 == 0:
            par += 1
        else:
            impar += 1
            
print('-'*20)
print(f' Foram digitados {par} números pares e {impar} números ímpares! \n Sendo que no total foram digitados {c} números!')
print('-'*20)
