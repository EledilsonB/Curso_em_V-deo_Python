'''
    Escreva um programa que leia um número n inteiro qualquer e mostre na tela os n primeiros elementos
    de uma sequência de Fibonacci.
'''

print('--- Sequência de Fibonnacci ---\n')
seq = int(input('Digite quantos elementos quer na sequência: '))
pNum = 0
sNum = 1
vezes = 0
print(f'{pNum} ⇾ {sNum}', end=' ⇾ ')

while vezes < seq:
    vezes +=1
    tNum = pNum + sNum
    print(f'{tNum}', end=' ⇾ ')
    pNum = sNum
    sNum = tNum
print('Fim')

# Fn = Fn-1 + Fn-2
# Fn => numero 'n'
