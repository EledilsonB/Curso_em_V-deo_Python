# Leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.

'''
1. ler a frase.
2. utilizar split e join para tirar espaços.
3. utilizando for, ler caractere por caractere.
4. tirar espaços.
5. verificar se é palíndromo
6. exibir
'''

frase = str(input('Digite uma frase, para saber se ela é um palíndromo:\n')).lower()

sep = frase.split()
usinagem = ''.join(sep)
rev = frase[::-1].split()

if usinagem == ''.join(rev):
    print(''.join(rev))
    print('Sua frase é um palíndromo!')
else:
    print('Não é um palíndromo')