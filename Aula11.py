# Cores no terminal

'''

        Estrutura do Código Padrão ANSI:

 \033[ESTILO;TEXTO;FUNDOm

    Estilo                Text                       Fundo
- 0 => none            - 30 => Branco               <= 40
- 1 => Bold            - 31 => vermelho             <= 41
- 4 => underline       - 32 => verde                <= 42
- 7 => negative        - 33 => amarelo              <= 43
                       - 34 => azul                 <= 44
                       - 35 => roxo                 <= 45
                       - 36 => azul claro           <= 46
                       - 37 => cinza                <= 47
'''

print('Eledilson')
print('\033[31m Eledilson')
print('\033[1;32;43m Eledilson')
print('\033[7;32;43m Eledilson') 
print('\033[4;31;40mEledilson')
print('\033[4;34m foda \033[35m- \033[36m se')