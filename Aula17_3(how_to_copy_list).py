# Quando igualamos uma lista à outra, elas ficam interligadas.

a = [1, 3, 5, 7, 9]
b = a
b[3] = 13
print(f'Lista A: {a}')
print(f'Lista B: {b}')

#####################   PARA FAZER UAM CÓPIA DA LISTA   #####################

c = a[:] # Dessa forma eu atribuo todos os valores de 'a' à lista 'c'.
c[2] = 37

print(f'Lista C: {c}')