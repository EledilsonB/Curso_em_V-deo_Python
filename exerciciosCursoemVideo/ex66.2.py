soma = 0
qtd = 0
print('Flag de parada é "999".')
while True:
    num = float(input('Digite um número para a soma: '))
    if num == 999:
        break
    qtd +=1
    soma += num
print(f'A soma dos números foi: {soma}, a quantidade de números digitados foi: {qtd}')