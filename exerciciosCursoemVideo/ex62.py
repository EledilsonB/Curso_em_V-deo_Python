'''
    Melhore o desafio 61, perguntando para o usuário se ele quer mostrar mais alguns termos.
    O programa encerra quando ele disser que quer mostrar 0 termos.
'''

primT = int(input('Digite o primeiro termo para a PA: '))
razao  = int(input('Digite a razao: '))
ultiT = primT + 10 * razao
t = 0

while primT < ultiT:
    t += 1
    print(primT, end=' ')
    primT += razao
    while primT >= ultiT:
        opc = str(input('\nGostaria de ver mais alguns termos? [S/N]:  ')).lower().strip()
        if opc == 's':
            term = int(input('Quantos termos mais: '))
            ultiT = ultiT + term * razao
            while primT < ultiT:
                t += 1
                print(primT, end=' ')
                primT += razao
        elif opc == 'n':
            print('Encerrado!')
            print(f'Finalizado com {t} termos.')
            break
        else:
            print('valor não identificado!')