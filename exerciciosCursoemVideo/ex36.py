'''

 Escreva um programa para aprovar o rempréstimo bancário para a compra de uma casa. O programa vai perguntar o
valor da casa, o salário do comprador e em quantos anos ele vai pagar.
 Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o empréstimo será negado.

'''

nome = str(input('Qual nome do solicitante? \n'))
valor = float(input('Qual valor da casa? \n'))
tempo = int(input('Em quantos anos pretende pagar? \n'))
salario = float(input('Qual valor do seu lucro mensal? \n'))
idade = int(input('Quantos anos tem o solicitante? \n'))

valorMens = valor / (tempo*12)

if valorMens > salario * (30/100):
    print(f'Sr. {nome}, seu emprestimo foi negado! \nPois seu salário mensal é, {salario:.2f} e por tanto o valor',end='')
    print('ultrapassa 30% do salário!')
elif idade < 18:
    print(f'Sr. {nome}, Você não tem idade sufuciente para fazer emprestimo, emprestimo negado!')
elif valorMens <= salario * (30/100):
    print('Emprestimo aprovado!')
    print(f'Você deverá paga R${valorMens:.2f}, por mês!')
else:
    print('Digite valores válidos!!!')

