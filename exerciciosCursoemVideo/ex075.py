'''
    Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla.
    No final, mostre:

        a)  Quantas vezes apareceu o valor 9.
        b) Em que posição foi digitado o primeiro valor 3.
        c) Quais foram os núemros pares.
'''

wareHouseNums = ()
evenNums = ()
numOfT = 0
showPos = ''

for n in range(0, 4):
    nums = int(input('Digite um valor: '))
    wareHouseNums += (nums,)

    if nums % 2 == 0:
        evenNums += (nums,)

    elif 3 in wareHouseNums:
        pos = wareHouseNums.index(3) + 1
        showPos = f'O primeiro valor 3 está em: {pos}°, na lista!'

    elif nums != 3 and 3 not in wareHouseNums:
        showPos = f'O valor 3 não aparece na lista!'

    if nums == 9:
        numOfT += 1

print(f'O valor 9 apareceu {numOfT} vezes')
print(showPos)
print(f'Os valores pares são: {evenNums}')
