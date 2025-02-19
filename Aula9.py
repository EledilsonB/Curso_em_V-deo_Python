# Condição para dizer se o carro da pessoa está velho

idadeCar = int(input('Quantos anos tem seu carro? '))

if idadeCar >= 10:
    print('Seu carro está fora de linha!')
elif idadeCar < 10 and idadeCar >= 3:
    print('Seu carro está ficando velho!')
else:
    print('Seu carro é novo!!!')

# Exemplo de condição simplificada:

print(f'carro novo ' if idadeCar <= 3 else 'carro velho')

