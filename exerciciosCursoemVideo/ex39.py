'''
Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:

- Se ele ainda vai se alistar ao serviço militar.
- Se é a hora de se alistar.
- Se já passou do tempo do alistamento.

Mostrando o tempo que falta ou que já passou.
'''

from datetime import date

birth = int(input('Digite o ano de seu nascimento: \n'))
gener = str(input('Digite seu sexo: \n'))
age = date.today().year - birth

if age < 18 and gener == 'masculino':
    anos = 18 - age
    print(f'Faltam {anos} anos para você se alistar!')

elif age == 18 and gener == 'masculino':
    print(f'Está na hora de se alistar!')

elif age > 18 and gener == 'masculino':
    anos = age - 18
    print(f'Já passsou {anos} anos do seu alistamento!')

elif gener == 'feminino' and age < 18:
    anos = 18 - age
    print(f'Faltam {anos} anos para seu alistamento, porém não será obrigatório!')

elif gener == 'feminino' and age == 18:
    print(f'Não é obrigatório o alistamento!')

elif gener == 'feminino' and age > 18:
    anos = age - 18
    print(f'Já passou {anos} anos do seu alistamento!!!')
