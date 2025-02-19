'''
    Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o
    programa deverá perguntar se o usuário quer ou não continuar.
    No final, mostre:
        a)quantas pessoas tem mais de 18 anos.
        b)quantos homens foram cadastrados.
        c)quantas mulheres tem menos de 20 anos.
'''

age = 0
gender = ''
ext = 's'
major = 0
man = 0
wTwentyless = 0

while ext == 's':

    age = int(input('Digite sua idade: '))
    if age > 18:
        major += 1
    gender = str(input('Qual genero se indentifica[M/F]?\n ')).lower().strip()
    while gender[0] not in 'm f':
        gender = str(input('Qual genero se indentifica[M/F]?\n ')).lower().strip()
        print(gender[0])
    if gender[0] == 'm':
        man += 1
    elif gender[0] == 'f' and age < 20:
        wTwentyless += 1
    ext = str(input('Deseja continuar[S/N]?\n')).lower().strip()
    while ext[0] not in 's n':
        ext = str(input('Deseja continuar[S/N]?\n')).lower().strip()
        print(ext[0])
    print('-----'*3)

    if ext == 'n':
        print('Encerrando...')
        break

print(f'Ao total foram cadastrado(s) {major} maiore(s) de 18.')
print(f'{man} homem(ns) cadastrado(s) e {wTwentyless} mulhere(s) menore(s) de 20 anos.')