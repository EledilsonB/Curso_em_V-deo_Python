'''
    Crie um programa que leia vários números inteiros pelo teclado.
    O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada.
    No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsidferando a flag).
'''

num = 0
soma = 0
cont = 0
num = int(input('Digite outro número para a soma: '))

while num != 999:
    soma += num
    cont += 1
    num = int(input('Digite outro número para a soma: '))

print(f'Ao todo foram digitados {cont} números!')
print(f'A soma deles é: {soma}')
