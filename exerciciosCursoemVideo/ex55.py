# Faça um programa que leia o peso de 5 pessoas. No final, mostre qual foi o maior e o menor peso lidos.

menorpeso = -1
maiorpeso = 0


for p in range(0, 5):
    peso = float(input('Digite seu peso:\n '))
    print(peso)

    if p == 1:
        maiorpeso = peso
        menorpeso = peso
    else:
        if peso > maiorpeso:
            maiorpeso = peso
        elif peso < menorpeso:
            menorpeso = peso

print(f'Menor peso é: {menorpeso}Kg')
print(f'Maior peso é: {maiorpeso}Kg')

