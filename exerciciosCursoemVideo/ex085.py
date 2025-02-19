'''
    Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma lista única
    que mantenha separados os valores pares e ímpares. No final, mostre os valores pares e ímpares
    em ordem crescente.
'''
from random import randint
numbers = [[], []]
for number in range(0, 7):
    nums_dig = float(input(f'Digite o {number+1}° número: '))
    #nums_dig = randint(0, 100)

    if nums_dig % 2 == 0:
        numbers[0].append(nums_dig)
    else:
        numbers[1].append(nums_dig)

print(f'Valores digitados: {numbers}')
print(f'Pares: {sorted(numbers[0])}')
print(f'Ímpares: {sorted(numbers[1])}')
