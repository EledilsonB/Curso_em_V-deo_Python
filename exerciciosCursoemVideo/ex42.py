'''
Refaça o desafio 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:

 - Equilátero: todos os lados iguais.
 - Isósceles: dois lados iguais.
 - Escaleno: todos os lados diferentes.

'''
print('=-='*20)
print('Analisador de triângulos')
print('-=-'*20)

priReta = float(input('Digite um segmento de reta: '))
segReta = float(input('Digite outro segmento de reta: '))
terReta = float(input('Digite o último segmento: '))
print('\n')

if priReta + segReta > terReta and segReta + terReta > priReta and terReta + priReta > segReta:
    print(f'Os segmentos {priReta} + {segReta} + {terReta}, formam um triângulo!')

    if priReta == segReta and segReta != terReta or segReta == terReta and terReta != priReta or terReta == priReta and priReta!= segReta:
        print('Seu triângulo é Isóceles!')
    elif priReta == segReta and segReta == terReta:
        print('Seu triângulo é Equilátero')
    elif priReta != segReta and segReta != terReta and terReta != priReta:
        print('Seu triângulo é Escaleno!')
else:
    print('Não é possível formar um triângulo!')