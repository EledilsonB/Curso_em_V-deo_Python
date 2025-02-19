#valores = []
valores = list()
valores.append(3)
valores.append(6)
valores.append(1)

for cont in range(0, 3):
    valores.append(float(input('digite um valor: ')))

for valor in valores:
    print(f'{valor} ⇾', end=' ')

print('\nfuck that!')

for count, value in enumerate(valores): # o 'enumerate' pega tanto o index quanto o valor
    print(f'Na posição {count} encontrei o valor {value}')

print('here it out')