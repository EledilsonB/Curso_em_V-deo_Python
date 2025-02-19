# Leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.

frase = str(input('Digite uma frase: '))
sep = frase.split()
juntar = ''.join(sep)
inver = ''

for letras in range(len(juntar) - 1, -1, -1):
    inver += juntar[letras]

if juntar == inver:
    print(inver)
    print('Sua frase é um palíndromo!')
else:
    print('Sua frase não é um palíndromo!')