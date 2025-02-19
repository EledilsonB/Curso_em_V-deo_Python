'''
    Faça um programa que leia 5 valores numéricos e guarde-os em uma lista.
    No final, mostre qual foi o maior e qual foi o menor valor digitado e as suas respectivas
    posições na lista.
'''

import random

list_values = []
count = 0
minimalTerm = 0
maximalTerm = 0

for value in range(0, 5):
    count += 1
    list_values.append(float(input(f'Digite o {count}° valor: ')))

    #rand_nums = random.randint(1, 50)
    #list_values.append(rand_nums)
    #print(rand_nums, end=' ')

    if list_values[value] < minimalTerm or count == 1:
        minimalTerm = list_values[value]
    elif list_values[value] > maximalTerm:
        maximalTerm = list_values[value]


print(f'\nO maior termo encontrado, foi: {maximalTerm}, nas posições: ', end='')
for pos, val in enumerate(list_values):
    if maximalTerm == val:
        print(f'{pos+1}°,', end='')

print('\n')
print(f'O menor termo encontrado, foi: {minimalTerm}, nas posições: ', end='')
for pos, val in enumerate(list_values):
    if minimalTerm == val:
        print(f'{pos+1}°,', end='')
print()
