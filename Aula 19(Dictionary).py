# Exemplos de dicionários

eu = {
    'nome': 'Eledilson',
    'idade': 24,
    'sexo': 'M'
}
print(eu)
print('---'*10)

print(f'{eu['nome']} tem {eu['idade']} anos.')
print(eu.keys())
print(eu.values())
print(eu.items())
print('---'*10)


for c in eu.keys():
    print(f'chave: {c}')

for v in eu.values():
    print(f'valores: {v}')

for i in eu.items():
    print(f'itens: {i}')

print('---'*10)

del eu['sexo']
for c, v in eu.items():
    print(f'{c} = {v}')

print('---'*10)

eu['nome'] = 'João'
eu['peso'] = 90

for c, v in eu.items():
    print(c, '=', v)


print('---'*10)
pessoa = {}
list_pessoas = []

for p in range(0, 3):
    pessoa['nome'] = str(input('seu nome: '))
    pessoa['idade'] = int(input('sua idade: '))
    pessoa['sexo'] = str(input('seu sexo: '))
    list_pessoas.append(pessoa.copy())
    if p != -1:
        print(' --- novo cadastro ---\n')


print(list_pessoas)
print('---'*10)

brasil = []
rj = {
    'UF': 'Rio de Janeiro',
    'Sigla': 'RJ',
}
sp = {
    'UF': 'São Paulo',
    'Sigla': 'SP',
}
mg = {
    'UF': 'Minas Gerais',
    'Sigla': 'MG',
}

brasil.append(rj)
brasil.append(mg)
brasil.append(sp)

print(brasil)
print(brasil[0]['Sigla'])
print(brasil[2]['UF'])
print('---'*10)


estado = dict()
brazil = list()

# for c in range(0, 3):
#     estado['UF'] = str(input('Unidade Federativa: '))
#     estado['Sigla'] = str(input('Sigla do Estado: '))
#     brazil.append(estado)
#
# print(brazil)


# Para criar cópias de Dicionário:
copia = 0
for c in range(0, 3):
    estado['UF'] = str(input('Unidade Federativa: '))
    estado['Sigla'] = str(input('Sigla do Estado: '))
    brazil.append(estado.copy())

print(brazil)
print('---'*10)

pessoa = {}
pessoas = []

for cont in range(0, 3):
    pessoa['nome'] = str(input(f'Digite o {cont + 1}° nome: '))
    pessoa['idade'] = int(input(f'Digite a {cont + 1} idade: '))
    pessoas.append(pessoa.copy())

print(pessoas)

print('---'*10)

estate = dict()
brazil2 = list()

for c in range(0, 3):
    estate['uf'] = str(input('Unidade Federativa: '))
    estate['sigla'] = str(input('Sigla do estado: '))
    brazil2.append(estate.copy())
for e in brazil2:
    for v in e.values():
        print(v, end=' ')
    print()

print('---'*10)






