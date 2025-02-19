
n1 = int(input('Digite o primeiro número para os cálculos: \n'))
n2 = int(input('Digite o segundo número para os cálculos: \n'))

soma = n1 + n2
divisao = n1 / n2
subitracao = n1 - n2
multiplicacao = n1 * n2
exponenciacao = n1 ** n2
diviInt = n1 // n2
resto = n1 % n2

print('A soma é: {}, \n a subitração é: {}, a multiplicação é: {}'.format(soma, subitracao, multiplicacao), end=' ')
print('A divisão é: {:.3f} e \n a exponenciação é: {}'.format(divisao, exponenciacao), end=' ')
print('A divisão inteira é: {} e o resto da divisão é: {}'.format(diviInt, resto))

# O "end=' '" serve para continuar na mesma linha
# O "\n" serve para pular linha

###########################################################################

nome = input('Qual é seu nome? \n')
print('Prazer em te conhecer {:>29}!'.format(nome))

name = input('Qual é seu nome? \n')
print('Prazer em te conhecer {:<29}!'.format(name))

nombre = input('Qual é seu nome? \n')
print('Prazer em te conhecer {:29}!'.format(nombre))

nickName = input('Qual é seu nome? \n')
print('Prazer em te conhecer {:^29}!'.format(nickName))

apelido = input('Qual é seu nome? \n')
print('Prazer em te conhecer {:=^29}!'.format(apelido))
