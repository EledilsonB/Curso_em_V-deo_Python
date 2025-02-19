'''
    Crie um programa onde o usuário digite uma expressão qualquer que use parênteses. Seu aplicativo deverá
    analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.
'''

exp = str(input('Digite uma expressão:\n'))
veri_pares = []

for caracter in exp:
    if caracter in '([{':
        veri_pares.append(caracter)
    elif caracter in ')]}':
        if len(veri_pares) > 0:
            veri_pares.pop()
        elif len(veri_pares) == 0:
            break

if len(veri_pares) == 0 and exp[0] not in ')]}':
    print('Sua expressão é válida!')
else:
    print('Sua expressão é inválida!')

