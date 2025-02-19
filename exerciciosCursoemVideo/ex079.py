'''
    Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma
    lista. Caso o número já exista lá dentro, ele não será adicionado.
    No final, serão exibidos todos os valores únicos digitados, em ordem crescente.
'''

empty_list = []
repeat_values = []
opt = 's'

while opt == 's':
    value = int(input('Digite o valor para adicionar à lista: '))

    if value not in empty_list:
        empty_list.append(value)
        empty_list.sort()
        print('valor adicionado com sucesso...')
    else:
        repeat_values.append(value)
        print('Valor duplicado!')

    opt = str(input('Deseja adicionar outro valor à lista [S/N]?\n'))[0].lower().strip()
    while opt not in 'ns':
        opt = str(input('Deseja adicionar outro valor à lista [S/N]?\n'))[0].lower().strip()

print('-='*30)
print(f'Os valores digitados foram: {empty_list}')
if len(repeat_values) >= 1:
    print(f'Os valores digitados repetidos foram: {repeat_values}')

