nome = input('Digite seu nome: ')

if nome == 'eledilson':
    print('Que nome lindo você tem!')
else:
    print('foda-se então')
print('Bom dia, {}!'.format(nome))

n1 = float(input('sua primeira nota: \n'))
n2 = float(input('sua segunda nota: \n'))

media = (n1 + n2) / 2
print('sua media é: {:.1f}'.format(media))

if media >= 7:
    print('boa nota')
else:
    print('que bosta')
