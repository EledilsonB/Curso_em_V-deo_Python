# Desenvolva um programa que pergunte a distância de uma viagem em Km. Calcule o preço da passagem, cobrando
# R$ 0,50 por km para viagens de até 200km e R$ 0,45 para viagens mais longas.

distancia = float(input('Digite a distância da sua viagem: '))

if distancia <= 200:
    taxa = distancia * .5
    print(f'O valor da sua passagem é: R$ {taxa:.2f}')
elif distancia > 200:
    taxa = distancia * .45
    print(f'O valor da sua passagem é: R${taxa:.2f}')
else:
    print('Digite uma distância válida, por favor!')
