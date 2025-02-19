'''
    Faça um program que tenha uma função chamda "área", que receba as dimensões de um terreno retangular
    (largura e comprimento) e mostre a área do terreno.
'''

def area(largura, comprimento):
    print()
    print('=-'*15)
    print('   Tamanho do terreno   ')
    print('---'*8)
    print(f'A área do terreno de {largura} x {comprimento} é de {comprimento*largura}m²')
    print('-='*15)
    print()


print('------')
largura = float(input('Largura do Terreno (m): '))
comprimento = float(input('Comprimento do Terreno (m): '))
area(largura, comprimento)

