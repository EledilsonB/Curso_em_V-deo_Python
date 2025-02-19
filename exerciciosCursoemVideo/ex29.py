# Faça um programa que leia a velocidade de um carro.
# Se ele ultrapassar 70 KM/h, mostre uma mensagem dizendo que ele foi multado.
# A multa vai custar R$7,00 por cada Km acima do limite.

from time import sleep

print('...Velocidade máxima 80km/h...')
velocidade = float(input('Digite sua velocidade: \n'))
print('Processando dados...')
sleep(2)

if velocidade > 80:
    multa = (velocidade - 80) * 7
    print('Você ultrapassou o limite de velocidade!')
    print(f'Sua multa será de R${multa:.2f}')
else:
    print('Você está na velocidade permitida! \nBoa viagem!!!')

