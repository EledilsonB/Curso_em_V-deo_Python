'''
    Crie um programa que leia o nome e o preço de vários produtos. O programador deverá perguntar se o usuário vai continuar.
    No final, mostre:
        a) Qual é o total de gasto na compra.
        b) Quantos produtos custam mais de R$1000.
        c) Nome do produto mais barato.
'''

resp = 's'
totG = 0
caro = 0
barato = 0
baratoN = ''
cont = 0
r = ['n', 's', 'sim', 'não', 'nao']

while resp == 's':
    nomeP = str(input('Qual o nome do próximo produto?\n')).lower().strip()
    precoP = float(input('Quanto custou?\nR$'))
    totG += precoP
    if precoP > 1000:
        caro += 1
    if cont == 1 or precoP < barato:
        barato = precoP
        baratoN = nomeP
    resp = str(input('Gostaria de cadastrar outro produto?\n')).lower().strip()
    if resp not in r:
        resp = str(input('Gostaria de cadastrar outro produto?\n')).lower().strip()
    elif resp == 'n':
        break

print(f'O total gasto na compra foi: {totG}')
print(f'Ao total foram {caro} produtos que custaram mais de R$1000.')
print(f'O produto mais barato foi: {baratoN} e o valor foi de R${barato}.')