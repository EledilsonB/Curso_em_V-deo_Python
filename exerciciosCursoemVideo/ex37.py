'''
Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão:

- 1 para Binário
- 2 para Octal
- 3 para Hexadecimal

'''


num = int(input('Digite um número qualquer: '))
base = int(input('Digite para qual base gostaria de converter... \nBinário(1), Octal(2) ou Hexadecimal(3)?\n'))

if base == 1:
    print(f'{num} convertido para BINÁRIO, é igual à {bin(num)[2:]}')
elif base == 2:
    print(f'{num} convertido para OCTAL, é igual à {oct(num)[2:]}')
elif base == 3:
    print(f'{num} convertido para HEXADECIMAL, é igual à {hex(num)[2:]}')
else:
    print('Opção inválida!')





