preco = total = totmil = menor = cont = 0
barato = ''

while True:
    produto = str(input('Digite o nome do produto:\n')).strip().lower()
    preco = float(input('Digite o valor do produto:\nR$'))
    cont += 1
    total += preco
    if preco > 1000:
        totmil += 1
    if cont == 1 or preco < menor:
        menor = preco
        barato = produto
    resp = str(input('Quer continuar?\n'))
    while resp not in 's n':
        resp = str(input('Quer continuar?\n')).lower().strip()[0]
    if resp == 'n':
        break

print('{:-^40}'.format(' FIM DO PROGRAMA '))
print(f'O total da compra foi R${total:.2f}')
print(f'Temos {totmil} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi {barato} que custa R${menor:.2f}')

