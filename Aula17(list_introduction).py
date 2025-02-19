num = [2, 5, 9, 1]
randomItem = ('meu_ovo', 12)

num.append(3)
num.sort(reverse=True)
num.insert(3, 55)
num.pop()  # O método pop elimina o elemento de acordo com o indice.
num.pop(1)
num.insert(2, 2)
num.append(2)
num.remove(2)  # elimina o primeiro elemento rencontrado.
num.insert(0, 2)
num.extend(randomItem) # intera um objeto à lista.
num.append(5)
num.insert(1, 33)

if 5 in num:
    num.remove(5)


print(num)
print(f'Existem {num.count(2)} elementos 2 na lista')
print(f'A quantidade de números listados são: {len(num)}')

'''
precos = [1000, 1500, 1250, 2500]

def adicionar_imposto(preco):
	return preco * 1.1

precos_com_imposto = []
precos_com_imposto2 = []

for preco in precos:
	precos_com_imposto.append(adicionar_imposto(preco))

precos_com_imposto2 = map(adicionar_imposto, precos)
precos_com_imposto2 = map(adicionar_imposto, precos)


print(f'{precos_com_imposto}')
print(precos_com_imposto2, 'segundas tabela de imposto')
print(precos_com_imposto2)
'''