# Trabalhando com módulos

import math
import random
import emoji

num = float(input('Digite um número para o calculo da raiz: \n'))
root = math.sqrt(num)

print('A raiz de {} é iagual à {:.3f}!'.format(num, math.ceil(root)))

rand_num = random.randint(1, 500)
print('gerando núemros: {}'.format(rand_num))

print(emoji.emojize("Fuck you, motherfucker! :middle_finger:"))


#### biblioteca 'math' ###
# "sqrt" é um método de calculo de raiz quadrada.
# "ceil" serve para arredondar o número para cima.
# "floor" serve para arredondar para baixo.
# "trunc" serve para cortar a parte inteira do número.

### Biblioteca 'random' ###
# "random" é um método que gera números reais aleatórios entre 0 e 1.
# "randint" é um método que gera números aleatórios inteiros, tendo a possibilidade de escolher entre quais núemro seram gerados.
# .