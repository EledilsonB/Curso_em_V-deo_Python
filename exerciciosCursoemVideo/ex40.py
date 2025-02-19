'''
 Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final, de acordo
com a média atingida:

 - Média abaixo de 5,0: reprovado
 - Média acima de 7,0: aprovado
 - Média entre 5,0 e 6,9: Recuperação
'''


nota1 = float(input('Digite sua primeira nota: '))
nota2 = float(input('Digite sua segunda nota: '))
media = (nota1 + nota2) / 2

if media >= 7:
    print(f'Sua média é {media}, aluno aprovado!')
elif 5 >= media >= 5 and media < 7:
    print(f'Aluno de recuperação, sua média é {media}!')
else:
    print(f'Aluno reprovado, sua média é {media}!')