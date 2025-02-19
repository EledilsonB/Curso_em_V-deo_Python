
num = int(input('Digite um número: '))
fac = num
con = 1


for fac in range(5, 0, -1):
    if fac > 1:
        print(fac, 'x ', end='')
    else:
        fac *= con
        print(f'{fac} = {con}', end='')

# terminar