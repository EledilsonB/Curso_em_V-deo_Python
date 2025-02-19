# Condições Aninhadas


# ex.:
nome = input('Digite seu nome: ')
listaNome = ('Maria', 'Clara', 'Eduarda')

if nome == 'Eledilson' or 'eledilson':
    print('Que nome bonito!')
elif nome in listaNome:
    print('Que nome feminino bonito!!!')
else:
    print('Que nome feio!')

print(f'Boa noite, {nome}!')