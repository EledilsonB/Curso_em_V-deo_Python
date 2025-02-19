'''
    Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores "M" ou "F".
    Caso esteja errado, peça a digitação novamente até ter um valor correto.
'''

genero = ['masculino', 'feminino', 'f', 'm']
sexo = ''

while sexo not in genero:
    nome = str(input('Digite seu nome: ')).strip()
    sexo = str(input(f'Olá {nome}, Digite seu sexo [M/F] : ')).lower().strip()

if sexo == 'm':
    sexo = 'Masculino'
elif sexo == 'f':
    sexo == 'Femenino'

print(f'{nome.capitalize()}, você se identifica com o gênero {sexo.capitalize()}')