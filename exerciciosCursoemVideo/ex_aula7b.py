# Faça um programa que leia um número inteiro e mostre na tela o seu sucessor e seu antecessor.

num = int(input('Digite um número!'))

ant = num - 1
suc = num + 1

print('Seu número: {} \n o antecessor dele: {} \n O sucessor dele: {}'.format(num, ant, suc))


print('='*20)
# Crie um algoritmo que leia um número e mostre o seu dobro, triplo e sua raiz quadrada.

dob = num * 2
tri = num * 3
raiz = num ** (1/2)

# pow(num, (1/2)) => também calcula a raiz quadrada

print('O dobro de {}, é {} \n O triplo é {} e a raiz quadrada é {:.3f}'.format(num, dob, tri, raiz))


print('='*20)
# Desenvolva um programa que leia as duas notas de um aluno e calcule a sua média.

nota1 = float(input('Digite a sua primeira nota: \n'))
nota2 = float(input('Digite sua segunda nota: \n'))
media = (nota1 + nota2) / 2

print('Sua média é: {:.2f}!'.format(media))

print('='*20)
# Escreva um program que leia um valor em metros e exiba convertendo em centimetros e milímetros

metro = float(input('Digite quantos metro precisa converter? \n'))

km = metro / 1000
hm = metro / 100
dam = metro / 10
dm = metro * 10
cm = metro * 100
mm = metro * 1000

print('{:.2f}km ==> {:.2f}hm ==> {:.2f}dam ==> {:.2f}m ==> {:.2f}dm ==> {:.2f}cm ==> {:.2f}mm'
      .format(km, hm, dam, metro, dm, cm, mm))


print('='*20)
# faça um programa que leia um número inteiro qualquer e mostre sua tabuada

mult = int(input('Digite um núemero para a tabuada: \n'))

print('='*20)
print('{} X 1'.format(mult), '= {}'.format(mult*1))
print('{} X 2'.format(mult), '= {}'.format(mult*2))
print('{} X 3'.format(mult), '= {}'.format(mult*3))
print('{} X 4'.format(mult), '= {}'.format(mult*4))
print('{} X 5'.format(mult), '= {}'.format(mult*5))
print('{} X 6'.format(mult), '= {}'.format(mult*6))
print('{} X 7'.format(mult), '= {}'.format(mult*7))
print('{} X 8'.format(mult), '= {}'.format(mult*8))
print('{} X 9'.format(mult), '= {}'.format(mult*9))
print('{} X 10'.format(mult), '= {}'.format(mult*10))
print('='*20)


# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.

print('='*20)
real = float(input('Quantos reais você tem? R$\n'))
dolar = float(5.12)
conversao = real / dolar
print('Você pode comprar US${:.2f} dólares'.format(conversao))

print('='*20)

# Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade
# de tinta necessária para pintá-la, sabendo que cada litro de tinta, pinta uma área de 2m².

base = float(input('Base da parede: \n'))
altura = float(input('Altura da parede: \n'))
area = base * altura
tinta = area / 2

print('Sua parede é de {:.2f}m X {:.2f}m e tem {:.2f}m² de largura'.format(base, altura, area))
print('Você irá precisa de {:.2f} litros de tinta para pintar sua parede toda!'.format(tinta))

print('='*20)

# faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.

produto = float(input('Digite o preço do produto para re-calcular! \n'))
desc = produto * 0.05
desc2 = produto*5/100
calc = produto - desc
calc2 = produto - desc2

print('valor do seu produto com 5% de desconto: {:.2f} '.format(calc))
print('valor do seu produto com 5% de desconto: {:.2f} '.format(calc2))

print('='*20)

# faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.

salario = float(input('Digite seu salário: \nR$'))
aumento = salario * 0.15
# aumento = salario * 15 / 100
sal_recalc = salario + aumento

print('Seu salário teve um reajuste de 15%, agora você recebe: R${:.2f}'.format(sal_recalc))

print('='*20)
# Conversor de temperatura

celsius = float(input('Digite quantos graus celsius está agora: '))

fahrenheit = celsius * 9 / 5 + 32

print('Sua temperatura em {}°C. \n Em {}°F.'.format(celsius, fahrenheit))

print('='*20)

# Escreva um programa que pergunte a quantidade de km percorrido por um carro alugado e a quantidade de dias pelos
# quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0.15 por km rodado.

km = float(input('Quantos Kms rodados? \n'))
dias = int(input('Quantos dias de uso? \n'))

preco = (dias * 60) + (.15 * km)

print('Você deverá pagar R${:.2f}, pelo aluguel e Km percorridos com o veículo!'.format(preco))






