num_extenso = ('zero', 'um', 'dois', 'três', 'quatro','cinco',
               'seis','sete','oito','nove','dez',
               'onze','doze','treze','quatorze','quinze',
               'dezesseis','dezesste','dezoito','dezenove','vinte')

while True:
    num = int(input('Digite um núemero entre 0 e 20: '))
    if 0 <= num <= 20:
        break
    print(f'Tente novamente. ')
print(f'Você digitou o número {num_extenso[num]}')