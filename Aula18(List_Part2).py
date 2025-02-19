# Parte 2 de Listas
# Compressão de Listas
# Comprehenssion List

pessoas = [['Pedro', 15], ['Maria', 19], ['João', 32]]

print(pessoas[0][0])
print(pessoas[1][1])
print(pessoas[2][0])
print(pessoas[1])

# Fazendo testes
print('\ntestando .......\n')

teste = list()
teste.append('Eledilson')
teste.append(40)
print(teste)
galera = list()
galera.append(teste[:]) # Clonando uma lista, estou colocando um 'clone' de teste dentro de galera
print(galera)
teste[0] = 'Maria'
teste[1] = 22
galera.append(teste[:])
teste[0] = 'Bernard'
teste[1] = 31
galera.append(teste)

print(galera)

print('\ntestando .......2\n')

people02 = [['ELe', 12], ['joao', 34], ['BEr', 43], ['olpoop', 32]]
print(people02[2][1])

people02.append(['José', 49])
print('people', people02)

very_people = list()
very_people.append(people02[:])
print('very peole', very_people)
print(very_people[0])
print(very_people[0][0:3])
print(very_people[0][2][1])
print('very+people', very_people)

print('\ntestando .......3\n')

listaN = [['Eledilson', 24], ['Joao', 22], ['Jose', 32], ['Maria Clara', 19]]

for people in listaN:
    print('...')
    print(f'Nome: {people[0]} ---- Idade: {people[1]}')

print('\ntestando .......\n4')

dados = list()
galera02 = list()

for count in range(0, 3):
    dados.append(str(input('Seu nome: ')))
    dados.append(int(input('Sua idade: ')))
    galera02.append(dados[:])
    dados.clear()

print(galera02)

totMaior = totMenor = 0

for p in galera02:
    if p[1] >= 21:
        print(f'{p[0]}, é maior de idade.')
        totMaior += 1
    else:
        print(f'{p[0]}, é menor de idade')
        totMenor += 1

print(f'Temos {totMaior} maiores de idade e {totMenor} menores de idade.')