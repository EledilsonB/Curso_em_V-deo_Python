'''
    Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário.
    No final, mostre o conteúdo da estrutura na tela.
'''

inf_alunos = {}

inf_alunos['Nome'] = str(input('Digite o nome do aluno:\n')).lower().strip()
inf_alunos['Media'] = float(input(f'Digite a média de {inf_alunos['Nome'].title()}: '))

if inf_alunos['Media'] > 6:
    print(f'{inf_alunos['Nome'].title()} foi aprovado!')
    inf_alunos['Situacao'] = 'Aprovado'
elif inf_alunos['Media'] > 4.5:
    print(f'Aluno {inf_alunos['Nome'].capitalize()} está de recuperação!')
    inf_alunos['Situacao'] = 'Recuperação'
else:
    print(f'Aluno {inf_alunos['Nome'].title()} reprovado, nota {inf_alunos['Media']} é abaixo da média esperada!')
    inf_alunos['Situacao'] = 'Reprovado'

for k, v in inf_alunos.items():
    print(k, '=>', v)

