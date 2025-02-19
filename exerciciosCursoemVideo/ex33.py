# Faça um programa que leia 3 números e mostre qual é o maior e qual é o menor.

primeiro = float(input('Digite o primeiro valor: '))
segundo = float(input('Digite o segundo valor: '))
terceiro = float(input('Digite o terceiro valor: '))

menor = primeiro

if segundo < primeiro and segundo < terceiro:
    menor = segundo
if terceiro < primeiro and terceiro < segundo:
    menor = terceiro

maior = terceiro

if segundo > primeiro and segundo > terceiro:
    maior = segundo
if primeiro > segundo and primeiro > terceiro:
    maior = primeiro

print(f'O menor número digitado foi: {menor}')
print(f'O maior número digitado foi: {maior}')

