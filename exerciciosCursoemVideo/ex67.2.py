while True:
    num = int(input('Digite um número para a tabuada: '))
    if num < 0:
        break
    for cont in range(0, 11):
        print(f'{cont} x {num} = {cont*num}')

