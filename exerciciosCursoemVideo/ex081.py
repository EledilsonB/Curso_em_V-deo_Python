'''
    Crie um programa que vai ler vários números e colocar e uma lista.
    Depois disso, mostre:

        a) Quantos números foram digitados.
        b) A lista de valores, ordenada de forma decrescente.
        c) Se o valor 5 foi digitado e está ou não na lista.
'''


nums = []
count = 0
answr = ''
stat = ['não', 'no', 'nao', 'n', 'sim', 'yes', 'y', 's']
pos5 = ''

def bubbleDesc(nums):
    lenght = len(nums) -1
    for travel in range(lenght):
        for elem in range(lenght):
            if nums[elem] < nums[elem + 1]:
                nums[elem], nums[elem+1] = nums[elem+1], nums[elem]

while answr != 'n':
    numbers = int(input('Digite um número para a lista: '))
    count += 1
    pos5 = ''
    nums.append(numbers)
    bubbleDesc(nums)
    for fiv in nums:
        if 5 in nums:
            alt1 = f'Temos o número 5 na posição {(nums.index(5) + 1)}'
            pos5 = alt1
        else:
            alt2 = 'Não temos o número 5 na lista.'
            pos5 = alt2
    answr = str(input('Deseja continuar [s/n]:\n'))[0].lower().strip()
    while answr not in stat:
        answr = str(input('Deseja continuar [s/n]:\n'))[0].lower().strip()

def position5(nums):
    if 5 in nums == 1:
        print(f'Temos o número 5 na posição {nums.index() + 1}°')
    elif (5 in nums) and nums.index(5) >= 2:
        print(f'Temos o número 5 nas posições ', end='')
        for pos, val in enumerate(nums):
            if val == 5:
                print(f'{pos+1}°', end=' ')
    else:
        print('Não temos o número 5 na lista.')

print('\n')
print('=-'*40)
print(nums)
position5(nums)
print(f'\nAo total foram digitados {count} número(s).')
print('=-'*40)
