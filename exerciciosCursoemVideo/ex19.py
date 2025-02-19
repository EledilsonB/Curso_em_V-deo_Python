# Um professor quer sortear um dos seus 4 alunos para apagar o quadro. Faça um programa que ajude ele, lendo
# o nome escolhido.

from random import choice

n1 = str(input('Primeiro aluno: '))
n2 = str(input('Segundo aluno: '))
n3 = str(input('Terceiro aluno: '))
n4 = str(input('Quarto aluno: '))

listAlunos = [n1, n2, n3, n4]
escolhido = choice(listAlunos)

print('O aluno escolhido foi {}'.format(escolhido))
