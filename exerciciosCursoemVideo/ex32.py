# Faça um programa que identifique se um ano é bissexto ou não

from datetime import date

ano = int(input('Digite um ano para verificar se é BISSEXTO: \n'))

if ano == 0:
    ano = date.today().year
    print(ano)
if ano % 4 != 0:
    print(f'Ano de {ano} não é bissexto!')
elif ano % 4 == 0:
    if ano % 100 != 0 or ano % 400 == 0:
        print(f'Ano de {ano}, é bissexto!')
    else:
        print(f'Ano de {ano}, não é bissexto!')
else:
    print('Error')


