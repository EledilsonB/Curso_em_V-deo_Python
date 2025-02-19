'''
    Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até vinte.
    Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.
'''

num_extenso = ('zero', 'um', 'dois', 'três', 'quatro','cinco',
               'seis','sete','oito','nove','dez',
               'onze','doze','treze','quatorze','quinze',
               'dezesseis','dezesste','dezoito','dezenove','vinte')

rep = 's'


while rep != 'n':
    num_dig = int(input('Digite um número para saber o resultado por extenso: '))

    while num_dig > 20 or num_dig < 0:
        #if num_dig > 20 or num_dig < 0:
       num_dig = int(input('Digite novamente o número: '))

    print(f'O número {num_dig} por extenso, é: {num_extenso[num_dig]}')
    rep = str(input('Gostaria de tentar novamente? [s/n]\n'))[0:1].lower().strip()
    if rep not in ['n', 's']:
        rep = str(input('Gostaria de tentar novamente? [s/n]\n')).lower().strip()