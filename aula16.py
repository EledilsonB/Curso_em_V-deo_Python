lanche = ('hamburguer', 'suco', 'pizza', 'pudim', 'Batata Frita')

for c in lanche:
    print(c, end=' | ')

# Tuplas são imutáveis
# Uma tupla pode ser sem parênteses também, mas por organização, sempre usar com parênteses.

print('\n')
print(lanche[2:])
print(lanche[-2:])

for cont in range(0, len(lanche)):
    print(f'Vou comer {lanche[cont]}')
print('Comi pra caramba!')

print(sorted(lanche)) # Repare que ele transoformou a tupla em lista
print(lanche)

a = (2,4,5)
b = (3,4,5,7,8)
c = b + a

print(c)
print(len(c))
print(c.count(4))
print(c.index(5, 3)) # pegando o índice de 5 a partir da posição 3.
print(c.index(4)) # pegando o primeiro índice de 4


pessoa = ('eledilson', 24, 'H', 1.7)
del(pessoa)

print(pessoa)


