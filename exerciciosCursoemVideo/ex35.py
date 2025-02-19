# Desenvolva um programa que leia o comprimento de 3 retas e diga ao usuário se elas podem ou não
# formar um triângulo.
print('-=-'*20)
print('Analisador de Triângulos')
print('-=-'*20)
priReta = float(input('Digite o Comprimento do primeiro lado: '))
segReta = float(input('Digite o comprimento do segundo lado: '))
terReta = float(input('Digite o comprimento do terceiro lado: '))

if priReta + segReta > terReta and segReta + terReta > priReta and terReta + priReta > segReta:
    print(f'A soma de {priReta} + {segReta} + {terReta}, pode formar um triângulo!')
else:
    print('Não é possível formar um triângulo!')