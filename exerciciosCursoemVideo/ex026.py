# Faça um programa que leia uma frase pelo teclado e mostre quantas vezes aparece a letra “A”, em que posição ela
# aparece a primeira vez e em que posição ela aparece a última vez.

frase = str(input('Digite uma frase: ')).strip().lower()

contagem = frase.count('a')

print(f'A letra "A" aparece {contagem} vezes')
print(f'A posição inicial de "A", é: {frase.find("a") + 1}')
print(f'A posição final de "A", é: {frase.rfind("a") + 1}')

