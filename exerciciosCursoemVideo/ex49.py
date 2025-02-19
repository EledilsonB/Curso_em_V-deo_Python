'''
    Crie uma tabuada do número que o usuário escolher.
'''

num = int(input('Digite um número para a tabuada!\n'))
print('#'*30)
print(f'       tabuada de {num}       ')
#:^{10}

for n in range(0, 11):
    mult = n * num
    print(f'{num} x {n} = {mult}')

print('#'*30)
