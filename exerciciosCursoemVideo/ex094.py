'''
    Crie um programa que leia nome, sexo e idade de várias pessoas, guardando os dados de cada pessoa em um dicionário
    e todos os dicionários em uma lista. No final, mostre:
'''

cadastrar = str(input('Deseja cadastrar uma pessoas [S/N]?\n ')).upper().strip()
tot_idade = media_idade = tot_pessoas_cadastradas = tot_mulher = 0

pessoa = dict()
pessoas_cadastradas = list()
idade_acima_media = list()

while cadastrar:
    tot_pessoas_cadastradas += 1
    pessoa['nome'] = str(input(f'Digite o nome da {tot_pessoas_cadastradas}ª pessoa: ')).title().strip()
    pessoa['idade'] = int(input(f'Digite a idade da {tot_pessoas_cadastradas}ª pessoa: '))
    pessoa['sexo'] = str(input(f'Digite o sexo [M/F] da {tot_pessoas_cadastradas}ª pessoa: ')).upper().strip()

    tot_idade += pessoa['idade']
    media_idade = tot_idade/tot_pessoas_cadastradas

    if pessoa['sexo'] == 'F':
        tot_mulher += 1

    while pessoa['sexo'] not in 'MF':
        print('ERRO! Digite um sexo válido!')
        pessoa['sexo'] = str(input(f'Digite o sexo [M/F] da {tot_pessoas_cadastradas}ª pessoa: ')).upper().strip()
        print()

    pessoas_cadastradas.append(pessoa.copy())



    cadastrar = str(input('Deseja cadastrar outra pessoas [S/N]?\n ')).upper().strip()
    if cadastrar == 'N':
        break
    else:
        cadastrar = True



print(f'O total de pessoas cadastradas, é: {tot_pessoas_cadastradas}')
print(f'A média de idade das pessoas cadastradas, é: {media_idade}')

mulheres = [dicionario['nome'] for dicionario in pessoas_cadastradas if dicionario['sexo'] == 'F']
print(f'As mulheres cadastradas, são: {mulheres}')
print(f'O total de mulheres cadastradas, é: {tot_mulher}')

idade_acima_media = [(p['nome'], p['idade']) for p in pessoas_cadastradas if p['idade'] >= media_idade]

print(f'Uma lista das idades acima da média: {idade_acima_media}')

