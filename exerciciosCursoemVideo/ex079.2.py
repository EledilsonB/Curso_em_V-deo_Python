numeros = []
while True:
    n = int(input('Digite um valor: '))
    if n not in numeros:
        numeros.append(n)
        print('valor adicionado com sucesso...')
    else:
        print('Valor duplicado! Não vou adicionar...')
    r = str(input('Quer continuar? [s/n] \n'))[0]. strip()
    if r in 'nN':
        break

print('-='*30)
numeros.sort()
print(f'Você digitou os valores {numeros}')
