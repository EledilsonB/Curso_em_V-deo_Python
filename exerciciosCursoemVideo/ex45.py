# Crie um programa que jogue jokenpô com você.

# - pegar o valor do usuário;
#       - usar como números
# - lista com as opções, tanto para o pc quanto para o jogador acessar.
# - seleção aleatória do pc
# - criar condicionais



import random
from time import sleep

print('-=-'*18)
print('--=--=--=--=-- Vamos jogar JokenpÔô!!! --=--=--=--=--')
print('--=--=--=--=--=--    ✊,🖐️,✌️    --=--=--=--=--=--=--️️')
print('-=-'*18)

jogador = int(input('Pedra[0], Papel[1] ou Tesoura[2] ??? \n'))
jok = ('pedra ✊', 'papel 🖐️', 'tesoura✌️')
pc = random.choice(jok)

print('JO...')
sleep(.5)
print('KEN...')
sleep(.5)
print('PÔÔÔ !!!')
sleep(.5)

if jogador == 0:
    jogador = jok[0]

    # se jogador pedra e pc papel
    if pc == jok[1]:
        print(pc, 'x', jogador)
        print(f'Você perdeu, papel ganha de pedra!!!')

    # se jogador pedra e pc tesoura
    elif pc == jok[2]:
        print(pc, 'x', jogador)
        print(f'Você venceu, pedra ganha de tesoura!!!')

    # se jogador pedra e pc pedra
    elif pc == jok[0]:
        print(pc, 'x', jogador)
        print(f'Empatouuu!')

elif jogador == 1:
    jogador = jok[1]
    # se não jogador papel e pc pedra
    if pc == jok[0]:
        print(pc, 'x', jogador)
        print(f'Você ganhouu, papel embrulha pedra!!!')

    # se jogador papel e pc tesoura
    elif pc == jok[2]:
        print(pc, 'x', jogador)
        print(f'Você perdeu, tesoura corta papel!!!')
    # se jogador papel e pc papel
    elif pc == jok[1]:
        print(pc, 'x', jogador)
        print(f'EMPATE!!!')

elif jogador == 2:
    jogador = jok[2]
    # se não jogador tesoura e pc pedra
    if pc == jok[0]:
        print(f'{pc} x {jogador}')
        print(f'Você perdeu!!! pedra ESMAGA tesoura! ')

    # se jogador tesoura e pc papel
    elif pc == jok[1]:
        print(f'{pc} x {jogador}')
        print(f'Você VENCEUUU! tesoura ganha de papel!!!')
    # se jogador tesoura e pc tesoura
    elif pc == jok[2]:
        print(f'{pc} x {jogador}')
        print('Deu empate!!!')
else:
    print('Opção inválida!!!')


















































