'''
    Crie um programa que vai ler vários números e colocar em uma lista.
    Depois disso, crie duas liostas extras que vão conter apenas os valores pares e os valores
    impares digitados, respectivamente.
    Ao final mostre o conteúdo das 3 listas geradas.
'''

nums = []
par = []
impar = []
resp = 's'
cont = 0

while resp == 's':
    cont += 1
    nums_dig = int(input(f'Digite o {cont}° número para a lista: '))
    nums.append(nums_dig)
    resp = str(input('Deseja continuar [s/n]?\n'))[0].lower().strip()
    while resp not in 'sn':
        resp = str(input('Deseja continuar [s/n]?\n'))[0].lower().strip()

for i in range(0, len(nums)):
    if nums[i] % 2 == 0:
        par.append(nums[i])
    else:
        impar.append(nums[i])

print('--- Lista de números digitados ---')
print(nums)
print('\n--- Lista de números Pares ---')
if not par:
    print('Lista vazia...')
else:
    print(par)

print('\n--- Lista de números Impares ---')
if not impar:
    print('Lista vazia...')
else:
    print(impar)
