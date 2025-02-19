# exemplos de função com parâmetros


def funcaoSep():
    print()
    print('-='*30)
    print('=-'*30)
    print()


def msn(txt):
    print('-'*30)
    print(txt)

msn('Foda-se')
msn('Todo mundo')
msn('Nessa porra')

funcaoSep()
# _________________________________________________________________________________________




def soma(a, b):
    s = a + b
    return f'O resultado da soma de {a} + {b} é: {s}'


print(soma(2, 19))
print(soma(12, 9))
print(soma(b=21, a=129))
print(soma(21, 129))
print(soma(b=1, a=19))
print(soma(b=2, a=29))


funcaoSep()

# _________________________________________________________
# Conceito de empacotamento de parâmetros.

def contador(* num):
    print(f'Recebi os valores {num} e ao total são {len(num)}.')


print(contador(1, 2, 4, 5))

print(contador(4, 5))

print(contador(5))

print(contador(5, 12, 4, 543, 13, 5, 65, 1, 54, 2))

funcaoSep()

# ---------------------------------------------------
# Argumentos compostos e iteráveis

def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos]*=2
        pos+=1


valores = [1, 2, 4, 65, 677, 8, 32, 5]
print(valores)
dobra(valores)
print(valores)


# ____________________________________________________________

def soma(* nums):
    s = 0
    for v in nums:
        s += v
    return f'O resultado da soma de {nums} é: {s}'


print(soma(1, 2, 4, 5))
print(soma(61, 22, 34, 45))
print(soma(112, 23, 4, 5, 432, 65, 10, 20, 4))
print(soma(1, 2, 4, 5))
print(soma(12, 24, 45, 57))
print(soma(1, 2, 41, 23, 55))
print(soma(12, 22, 4, 5))
print(soma(1, 2, 4, 5))
