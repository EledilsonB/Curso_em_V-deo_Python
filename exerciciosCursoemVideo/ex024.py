# Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "santo".

cidade = str(input('Digite o nome da cidade: ')).capitalize().strip()

if cidade[0:5] == 'Santo':
    print('Sua cidade começa com "Santo"')
else:
    print(cidade)
