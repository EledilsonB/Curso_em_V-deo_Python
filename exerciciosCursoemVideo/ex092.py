'''
    Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-os (com idade)
    em um dicionário se por acaso a CTPS for diferente de zero, o dicionário receberá também o ano de
    contratação e o salário. Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.
'''

import datetime as dt

cadastros = {}
continuar = True
c = 0
hoje = dt.datetime.now()

def calculoContribuicao(*args):
    if CT != 0:
        contratacao = str(input('Digite a data de contratação:\nEx.:"dd/mm/AAAA":  '))
        data_contratacao = dt.datetime.strptime(contratacao, "%d/%m/%Y")
        idade_contrat = data_contratacao.year - dataNascimento.year - ((data_contratacao.month, data_contratacao.day) < (dataNascimento.month, dataNascimento.day))
        print()
        print()
        print(idade_contrat)
        print(data_contratacao)
        print(idade)
        print(dataNascimento)
        print()
        print()
        while data_contratacao < dataNascimento or idade_contrat < 16:
            print('Digite uma data de contratação válida ou que seja contratado acima de 16 anos!')
            contratacao = str(input('Digite a data de contratação:\nEx.:"dd/mm/AAAA":  '))
            data_contratacao = dt.datetime.strptime(contratacao, "%d/%m/%Y")
            print()
            print()
            print(idade_contrat)
            print(data_contratacao)
            print(idade)
            print(dataNascimento)
            print()
            print()

        else:
            cadastros['Contratacao'] = data_contratacao.date().strftime("%d/%m/%Y")
            salario = float(input('Digite o seu salário: '))
            cadastros['Salario'] = salario
            anoContrat = [1996, 2001, 2006, 2011]
            if data_contratacao.year <= anoContrat[0] and genero == 'm':
                contribuicao = (anoContrat[0] / 12) + 65
                print(f'Você irá se aposentar em {contribuicao}')
            elif data_contratacao.year <= anoContrat[0] and genero == 'f':
                contribuicao = (anoContrat[0] / 12) + 62
                print(f'Você irá se aposentar em {contribuicao}')
            elif data_contratacao.year <= anoContrat[1] and genero == 'm':
                contribuicao = (anoContrat[1] / 12) + 65
                print(f'Você irá se aposentar em {contribuicao}')
            elif data_contratacao.year <= anoContrat[1] and genero == 'f':
                contribuicao = (anoContrat[1] / 12) + 62
                print(f'Você irá se aposentar em {contribuicao}')
            elif data_contratacao.year <= anoContrat[2] and genero == 'm':
                contribuicao = (anoContrat[2] / 12) + 65
                print(f'Você irá se aposentar em {contribuicao}')
            elif data_contratacao.year <= anoContrat[2] and genero == 'f':
                contribuicao = (anoContrat[2] / 12) + 62
                print(f'Você irá se aposentar em {contribuicao}')
            elif data_contratacao.year <= anoContrat[3] and genero == 'm':
                contribuicao = (anoContrat[3] / 12) + 65
                print(f'Você não irá se aposentar!')
            elif data_contratacao.year <= anoContrat[3] and genero == 'f':
                contribuicao = (anoContrat[3] / 12) + 62
                print(f'Você não irá se aposentar!')
            else:
                pass

print('Cadastro CTPS:')


while continuar:
    opc = str(input('Deseja cadastrar uma pessoa? [S/N]\n')).lower().strip()
    while opc != 'n' and opc != 'não' and opc != 'nao' and opc != 's' and opc != 'sim':
        opc = str(input('Deseja cadastrar uma pessoa? [S/N]\n')).lower().strip()
    if opc == 's' or opc == 'sim':
        c += 1
        nome = str(input(f'Digite o nome da {c}ª pessoa: \n')).title().strip()
        nascimento = str(input(f'Digite a data de nascimento da {c}ª pessoa:\nEx: "DD/MM/AAAA": '))
        CT = int(input(f'Digite o número da CT da {c}ª pessoa: \n'))
        genero = str(input(f'Digite seu gênero [M/F]: ')).lower().strip()
        dataNascimento = dt.datetime.strptime(nascimento, "%d/%m/%Y")
        idade = hoje.year - dataNascimento.year - ((hoje.month, hoje.day) < (dataNascimento.month, dataNascimento.day))
        cadastros['CadstroID'] = c
        cadastros['Nome'] = nome
        cadastros['Carteira de Trabalho'] = CT
        cadastros['Nascimento'] = dataNascimento.date().strftime("%d/%m/%Y")
        cadastros['Idade'] = idade
        cadastros['Genero'] = genero
        calculoContribuicao(CT, genero, dataNascimento)
    elif opc == 'n' or opc == 'não' or opc == 'nao':
        continuar = False
        break

print(cadastros)



