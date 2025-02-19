primeT = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))
cont = 1

while cont <= 10:
    print(primeT, end=' ')
    primeT += razao
    cont += 1
