# Faça um programa que leia um número de 0 à 9999 e mostre na tela cada um dos dígitos separados.

# 1. fazer um input pra receber o valor
# 2. separar o valor por espaço com o join + ' '
# 3. separar o valor pelos espaços, em uma substring com split
# 4. inserir as substrings

num = int(input('Digite um número de 0 à 9999: '))

unidade = num // 1 % 10
print(f'unidade: {unidade}')
dezena = num // 10 % 10
print(f'dezena: {dezena}')
centena = num // 100 % 10
print(f'centena: {centena}')
milhar = num // 1000 % 10
print(f'milhar: {milhar}')