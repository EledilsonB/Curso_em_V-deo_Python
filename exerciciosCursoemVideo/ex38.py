# Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma menssagem:
# - O primeiro valor é maior
# O segundo valor é maior
# Não existe valor maior, os dois são iguais.

priNum = float(input('Digite um número para a comparação... \n'))
segNum = float(input('Digite outro número para a comparação... \n'))

if priNum > segNum:
    print(f'O\033[33m primeiro valor\033[0;0m é\033[0;34m maior')
elif segNum > priNum:
    print(f'O\033[33m segundo valor\033[0;0m é\033[0;34m maior')
elif priNum == segNum:
    print(f'\033[33m Não existe\033[0;0m valor maior, os dois são\033[0;34m iguais.')

