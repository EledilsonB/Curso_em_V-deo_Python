#  Faça um programa que leia o nome completo de uma pessoa,
#  mostrando em seguida o primeiro e o último nome separadamente.

nome = str(input('Digite seu nome completo: \n')).strip().lower()

divi = nome.split()

pri = divi[0].capitalize()
#ult = divi.pop().capitalize()
ult = divi[len(divi) - 1].capitalize()

print(f'Olá {pri} {ult}, como vai?')

