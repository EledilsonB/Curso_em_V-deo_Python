'''
    Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando p usuário digitar
    o valor 999, que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma
    entre eles (desconsiderando a flag).
'''

sum = 0
nums = int(input('Digite um número inteiro: '))
qtd = 0

while nums != 999:
    qtd += 1
    sum += nums
    nums = int(input('Digite outro número: '))

print(f'''A quantidade de números digitadas foi: {qtd}
A soma dos números foi: {sum}''')