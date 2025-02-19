'''
    Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla.

    Depois disso, mostre a listagem de números gerados e também indeque o menor e o maior valor que estão na tupla.

'''

from random import randrange

wareNums = ()
bigNum = lowerNum = middle = 0

for gener in range(0, 5, 1):
    generate = randrange(0, 99, 1)
    wareNums += (generate,)
    if generate > bigNum:
        bigNum = generate
    if generate > lowerNum and gener == 0:
        lowerNum = generate
    if generate < lowerNum:
        lowerNum = generate

print(f'Os valores sorteados foram: {wareNums}')
print(f'O menor número entre eles, foi: {lowerNum}')
print(f'O maior número entre eles, foi: {bigNum}')
