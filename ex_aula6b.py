# Faça um programa que leia algo pelo teclado, mostre na tela o seu tipo primitivo e
# todas as informações possíveis sobre ele.

n = input('Digite algo: ')
print('O valor digitado é do tipo: {}'.format(type(n)))
print('O valor digitado está todo em maiúsculo: {}'.format(n.isupper()))
print('O valor digitado está todo em minúsculo: {}'.format(n.islower()))
print('O valor digitado é numérico: {}'.format(n.isnumeric()))
print('O valor digitado é alfabético: {}'.format(n.isalpha()))
print('O valor digitado é alfanumérico: {}'.format(n.isalnum()))
print('Esse valor só tem espaços: {}'.format(n.isspace()))
print('Esse valor está capitalizado: {}'.format(n.istitle()))

