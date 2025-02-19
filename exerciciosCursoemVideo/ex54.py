'''
   Crie um programa que leia o ano de nascimento de 7 pessoas. No final, mostre quantas pessoas ainda não atingiram
 a maioridade e quantos já são maiores.
'''
from datetime import datetime

ano = datetime.today().year
totmaior = 0
totmenor = 0

for a in range(1, 8):
    nascimento = int(input(f'Digite o ano de nascimento da {a}° pessoa:\n '))
    idade = ano - nascimento
    listage = idade
    if listage >= 21:
        totmaior += 1
    if listage < 21:
        totmenor += 1

print(f'São {totmaior} pessoas maiores!')
print(f'São {totmenor} pessoas menores!')