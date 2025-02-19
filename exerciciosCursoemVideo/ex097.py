'''
    Faça um programa que tenha uma função chamada escreva(), que receba um texto qualquer como um parâmetro e
    mostre uma mensagem com o tamanho adaptável.
'''

def escreva(msn):
    comprimento = len(mensagem)
    print('~~'*len(mensagem))
    print(f'{msn:^{len(mensagem)}}')
    print('~~'*len(mensagem))



mensagem = str(input('Digite a mensagem desejada:\n'))



escreva(mensagem)