'''
 Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição
de pagamento:

 - à vista dinheiro/cheque: 10% de desconto
 - à vista no cartão: 5% de desconto
 - en até 2x no cartão: preço normal
 - 3x ou mais no cartão: 20% de juros
'''

preco = float(input('Qual o valor do produto?\nR$ '))
formaP = str(input('Qual a forma de pagamento irá utilizar, à vista ou crédito?\n')).lower().strip()

# á vista
if formaP in 'a vista, vista, à vista, avista':
    formaP = str(input('Dinheiro, Cheque ou Débito?\n')).lower().strip()

    # á vista => Dinheiro ou cheque
    if formaP == 'dinheiro' or formaP == 'cheque':
        desc = (preco * 10/100)
        print(f'Você terá 10% de desconto.\nO valor a ser pago, é: R${preco - desc:.2f}')

    # á vista => débito
    elif formaP in 'débito, debito':
        desc = preco * 5/100
        print(f'Você terá 5% de desconto.\nO valor a ser pago, é: R${preco - desc:.2f}')
    # erro
    else:
        print('Digite uma forma de pagamento válida!')

# crédito
elif formaP in 'crédito, credito':
    parc = int(input('Em quantas vezes deseja parcelar? \n'))

    # até 2x no crédito
    if parc <= 2:
        print(f'O valor será {parc}x de R${preco/parc:.2f}.')

    # Acima de 2x
    elif parc >= 3 and parc <= 12:
        juros = preco * 20/100
        preco = preco + juros
        print(f'Dividindo em {parc}x terá um juros de 20%.\nEntão o valor da parcela será: R${preco / parc:.2f}.')

    elif parc > 12:
        print('Lamento, não parcelamos acima de 12x.')

# erro
else:
    print('Por favor, digite um valor válido!')

