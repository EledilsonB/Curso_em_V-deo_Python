# crie um programa que mostre na tela tela todos os números pares que estão no intervalo entre 1 e 50.

for n in range(1, 51):
    if n % 2 == 0:
        print(n)

print('#'*40)

#####################################3

# Uma maneira que gastaria menos memória de processamento, seria:

for n in range(2, 51, 2):
    print(n)