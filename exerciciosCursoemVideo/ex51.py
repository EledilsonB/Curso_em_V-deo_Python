# Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final,
# mostre os 10 primeiros termos dessa progressão.

primeT = int(input('Digite o primeiro termo: \n'))
razao = int(input('Digite a razão da P.A.: \n'))
decimo = primeT + (11 - 1) * razao

for c in range(primeT, decimo, razao):
    print(f'{c}', end=' ⇾ ')

print('Cabô!!!')

