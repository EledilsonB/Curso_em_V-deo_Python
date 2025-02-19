'''
    Crie um programa que leia vários números pelo teclado.
    No final da execução, mostre a média entre todos os valores e qual foi o maior e o menor valores lidos.
    O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.
'''

nums = int(input('Digite um número: '))
maior = nums
menor = nums
qtd = 1
soma = nums
resp = str(input('Quer continuar[S/N]? ')).lower().strip()

while resp != 'n':
    if resp != 's':
        resp = str(input('Quer continuar[S/N]? ')).lower().strip()
    else:
        nums = int(input('Digite outro número: '))
        qtd += 1
        soma += nums
        if maior < nums:
            maior = nums
        elif menor > nums:
            menor = nums
        media = soma / qtd
        resp = str(input('Quer continuar[S/N]? ')).lower().strip()


print(f'\nA quantidade de núemros digitados foi: {qtd}')
print(f'O maior número digitado foi: {maior}')
print(f'O menor número digitado foi: {menor}')
print(f'A média dos números digitados foi: {media:.2f}')

