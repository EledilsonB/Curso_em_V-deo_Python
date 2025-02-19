'''
    Crie um programa onde o usuário possa digitar 5 valores numéricos e cadastre-os em
    uma lista, já na posição correta de inserção (sem usar o método sort()).
    No final, mostre a lista ordenada na tela.
'''

numbers = []
count = 0

while count < 5:
    count += 1
    dig_nums = int(input(f'Digite o {count}° valor: '))
    numbers.append(dig_nums)
    n = len(numbers)

    for passada in range(n-1):
        for elem in range(n-1):
            if numbers[elem] > numbers[elem+1]:
                numbers[elem], numbers[elem+1] = numbers[elem+1], numbers[elem]
                



print(numbers)













