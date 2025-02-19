'''
 Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule se IMC e mostre seu status, de acordo com
a tabela abaixo:

 - Abaixo de 18.5 Abaixo do peso.
 - Entre 18.5 e 25: Peso ideal.
 - 25 até 30: Sobrepeso.
 - 30 até 40: Obesidade.
 - Acima de 40: Obesidade mórbida.
'''


peso = float(input('Digite seu peso(Kg): '))
altura = float(input('Digite sua altura(m): '))
imc = peso/ (altura*altura)

if imc < 18.5:
    print(f'Você está abaixo do peso!\nSeu IMC é: {imc:.2f}')
elif imc > 18.5 and imc < 24.9:
    print(f'Seu peso é o ideal!\nSeu IMC é: {imc:.2f}')
elif imc > 25 and imc < 29.9:
    print(f'Você está com Sobrepeso!\nSeu IMC é: {imc:.2f}')
elif imc > 30 and imc < 39.9:
    print(f'Você está obeso!\nSeu IMC é: {imc:.2f}')
else:
    print(f'Você está com obesidade mórbida!\nSeu IMC é: {imc:.2f}')


