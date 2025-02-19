'''
 Crie um programa que leia o nome completo de uma pessoa e mostre:

 1. O nome com todas as letras maiúsculas.
 2. O nome com todas minúsculas.
 3. Quantas letras ao todo (sem considerar espaços).
 4. Quantas letras tem o primeiro nome.

'''

nome = str(input('Digite seu nome: ')).strip()

print(nome.upper())

print(nome.lower())

divi = nome.split()

print('A soma das letras do seu nome: ', len(nome) - nome.count(' '))


print('A soma das letras do seu primeiro nome: ', len(divi[0]))
# ou nome.find(' ')