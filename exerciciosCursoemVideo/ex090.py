'''
    Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário.
    No final, mostre o conteúdo da estrutura na tela.
'''

from time import sleep

boletim = {}
alunos = []
resp = 's'
c = 0

while resp != 'n' and resp == 's':
    c += 1
    boletim['nome'] = str(input(f'Digite o nome do {c}° aluno: '))
    nota1 = float(input('Digite a 1ª nota do aluno: '))
    nota2 = float(input('Digite a 2ª nota do aluno: '))
    boletim['notas'] = [nota1, nota2]
    boletim['media'] = (nota2 + nota1) / 2
    alunos.append(boletim.copy())
    resp = str(input('Deseja cadastrar outro aluno?\n'))[0].lower().strip()

    while resp not in 'sn':
        resp = str(input('Deseja cadastrar outro aluno?\n'))[0].lower().strip()

print('Notas dos Alunos:')
print('==='*10)
print(f'{'ID':<5} {'Nome':<8} {'Média':>8}')
print('---'*10)

id = []
# for id in range(len(alunos)):
for itens in alunos:
    for indice in range(0, 1):
        print(f'{alunos.index(itens)+1:<5}{itens['nome']:<20}{itens['media']}\n', end='')
        id.append(alunos.index(itens)+1)

entrada = str(input('Deseja ver notas por bismestre [S/N]?\n'))[0].lower().strip()
while entrada not in 'ns':
    entrada = str(input('Deseja ver notas por bismestre [S/N]?\n'))[0].lower().strip()


while entrada == 's':
    print()
    exibir_nota = int(input('Deseja verificar nota de qual aluno [ID]?\n'))
    sleep(.5)
    if exibir_nota not in id:
        print('Esse ID não está na lista')
        exibir_nota = int(input('Deseja verificar nota de qual aluno [ID]?'))

    elif exibir_nota in id:
        print('Situação do Aluno:')
        print('===' * 10)
        for inf in alunos:
            for dados_inf in inf:
                print(inf[dados_inf], end=' ')
        print('\n')
        print('---' * 10)

        #print(f'{aluno['nome']:<8} {'1ª nota':<4} {'2ª nota':<4} {'Média':>8}')

        verificacao_continuacao = str(input('Deseja Continuar verificando as notas [S/N]?\n'))[0].lower().strip()
        if verificacao_continuacao == 'n':
            print('...')
            sleep(.5)
            print('Programa Encerrado!')


if entrada == 'n':
    print('...')
    sleep(.5)
    print('Programa Encerrado!')


