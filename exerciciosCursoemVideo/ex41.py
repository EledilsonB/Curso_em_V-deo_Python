'''
 A confederação nacional de natação precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria,
de acordo com a idade:

 - até 9 anos: mirim
 - até 14 anos: infantíl
 - até 19 anos: junior
 - até 25 anos: sênior
 - acima: master
'''

from datetime import date

birth = int(input('Digite seu ano de nascimento: '))

age = date.today().year - birth

if age <= 9:
    print(f'Você tem {age}, então é Mirim.')
elif age > 9 and age <= 14:
    print(f'Você tem {age} anos, então é Infantil.')
elif age > 14 and age <= 19:
    print(f'Você tem {age} anos, então é Júnior.')
elif age > 19 and age <= 25:
    print(f'Você tem {age} anos, então é Sênior.')
else:
    print(f'Você tem {age} anos, então é Master.')