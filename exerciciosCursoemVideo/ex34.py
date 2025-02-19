# Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.
# Para salários acima de R$1250,00, calcule um aumenot de 10%.
# Para os inferiores ou iguais, o aumento é de 15%.

sal = float(input('Digite seu salário: R$'))

if sal > 1250:
    porc = sal * (10/100)
    sal = sal + porc
    print(f'Salário recauculado: R${sal:.2f}, seu aumento foi de {porc:.2f}.')
elif sal <= 1250:
    porc = sal * (15/100)
    sal = sal + porc
    print(f'Salário recalculado: R${sal:.2f}, seu aumento foi de {porc:.2f}.')

