'''
    Desenvolva um programa que leia o nome, idade, e sexo de 4 pessoas.
    No final do programa, mostre:

        - A média de idade do grupo.
        - Qual é o nome do homem mais velho.
        - Quantas mulheres têm menos de 20 anos.
'''

somaIdade = 0
maiorIdade = 0
totMenores = 0
nomeVelho = ''

for c in range(1, 5):
    print(f'----- {c}° PESSOA -----')
    nome = str(input('Nome: ')).lower().strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).lower().strip()

    somaIdade += idade
    if sexo == 'm' and idade > maiorIdade:
        maiorIdade = idade
        nomeVelho = nome
    elif sexo == 'f' and idade < 20:
        totMenores += 1

mediaIdade = somaIdade / c

print(f'A média de idade do grupo é: {mediaIdade}')
print(f'O homem mais velho registrado é o {nomeVelho} e têm: {maiorIdade} anos')
print(f'Temos um total de {totMenores} mulheres com menos de 20 anos!')