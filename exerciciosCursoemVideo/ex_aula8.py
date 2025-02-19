# Crie um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira.

import math
import random

num = float(input('Digite um número real para analisar seu inteiro: \n'))


print('A parte inteira de {}, é {}.        utilizando "trunc"'.format(num, math.trunc(num)))
print('A parte inteira de {}, é {}.        utilizando "int"'.format(num, int(num)))

print('='*20)

# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e
# mostre o comprimento da hipotenusa.

catO = float(input('Informe o cateto Oposto de um triângulo retângulo: \n'))
catA = float(input('Informe o cateto Adjacente de um triângulo retângulo: \n'))
hip = math.sqrt((catA**2) + (catO**2))
# hip = ((catA**2) + (catO**2)) ** (1/2)
# hip = math.hypot(catO, catA)

print('O cateto Oposto é: {} \nO cateto Adjacente é: {} \nA sua Hipotenusa é: {:.2f}'.format(catO, catA, hip))

print('='*20)

# Crie um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
# Relações Trigonométricas	30°	     45°	60°
# Seno                  	1/2 	√2/2	√3/2
# Cosseno	                √3/2	√2/2	1/2
# Tangente                 	√3/3	   1	 √3

sen = catO / hip
cos = catA / hip
tg = catO / catA

print('O seno do seu triângulo retângulo é aproximadamente: {:.3f} '
      '\nO cosseno é aproximadamente: {:.3f} '
      '\nA tangênte é aproximadamente: {:.3f} '.format(sen, cos, tg))
############################################################################################################3

angulo = float(input('Digite um ângulo que você deseja: '))
seno = math.sin(math.radians(angulo))
cosseno = math.cos(math.radians(angulo))
tangente = math.tan(math.radians(angulo))

print('O ângulo de {} tem o SENO de {:.2f}. \nO COSSENO de {:.2f} \nA TANGÊNTE de {:.2f}'.format(angulo, seno, cosseno, tangente))

print('='*20)

# Um professor quer sortear um dos seus 4 alunos para apagar o quadro. Faça um programa que ajude ele, lendo
# o nome escolhido.

alunos = []
for cont in range(0, 4):
      nome = input('digite nome: \n')
      alunos.append(nome)

print('O aluno escolhido para apagar o quadro: {}'.format(random.choice(alunos)))

print('='*20)

# O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos.
# Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

alunos2 = []
for contador in range(0, 4):
      nomeAlu = input('Digite o nome dos alunos para a apresentação :\n')
      alunos2.append(nomeAlu)

random.shuffle(alunos2)
print('A ordem de apresentação será: \n')
print(alunos2)

# print('A ordem de apresentação será: ', random.shuffle(alunos2))

print('='*20)

# Faça um programa em python que abra e reproduza o áudio de um arquivo MP3.

# import os
# import playsound
'''
import pygame

pygame.mixer.init()
pygame.mixer.music.load('./assets/Arctic Monkeys - Do I Wanna Know_ (Official Video)(MP3_320K).mp3')
pygame.mixer.music.play()

# playsound.playsound('./assets/Arctic Monkeys - Do I Wanna Know_ (Official Video)(MP3_320K).mp3')

'''



















































































