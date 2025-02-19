#  Faça um programa que calcule a soma entre tofdos os números impares que são múltiplos de 3 e que
# e que se encontram no intervalo de 1 até 500.

soma = 0
cont = 0
for n in range(1, 500):
    if n % 2 != 0 and n % 3 == 0:
        cont += 1
        soma += n

print(f'A soma de todos os {cont} valores é: {soma}')








