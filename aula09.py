# Manipulando cadeias de Texto

'''

 No fatiamento de strings, para selecionar uma cadeia de caracteres, usamos 'nome[posiçãoDoCaractere]'.

 Se precisarmos selecionar de um determinado caractere até outro, utilizamos 'nome[posIni:posFinal]'.

 Se precisarmos selecionar de um até outro pulando caracteres, utilizamos 'nome[posIni:posFinal:pulos]'.

 Se precisarmos selecionar de um determinado caractere de um específico até o último, utilizamos 'nome[posIni:]'

 Se precisarmos selecionar de um determinado caractere do início até um específico, utilizamos 'nome[:posFinal]'

 Se precisarmos selecionar de um específico até o último pulando caracteres, utilizamos 'nome[posIni::pulos]'.

 Se precisarmos selecionar do início até um específico pulando caracteres, utilizamos 'nome[:posFinal:pulos]'.

 Lembrando que a posição final selecionada, nunca entra na cadeia selecionada.

                        Métodos

 - O método 'len(nome)' mostra o comprimento da string ou lista.

 - O método 'nome.count('o')', nesse caso vai contar quantas vezes aparece a letra 'o' minúscula.
 Podendo ser escrito dessa forma também, 'nome.count('o', numIniciContagem, numFinContagem)'.

 - 'nome.find('deo')' vai retornar onde ele ENCONTROU o começo de 'deo' na string. Se for passado dentro de 'find' algum
 caractere que não exista, ele me retorna -1.

 - 'nome.rfind('o')' vai retornar a última posição em que 'o' aparece no nome.

 - Temos um método para substituir uma cadeia de caracteres por outra, 'nome.replace('Python', 'Android')', esse método vai
substituir onde tiver escrito 'Python' por 'Android'. Ele substitui como se fosse uma cópia.

 - Método para trasformar os caracteres em Letra Maiúscula é, 'nome.upper()'.

 - Método para trasformar os caracteres em Letra Minusculas é, 'nome.lower()'.

 - Método 'nome.capitalize()' transforma todos os caracteres em minúsculo e somente o primeiro em Maiúsculo.

 - Método 'nome.title()' faz como se fosse um 'capitalize', só que palavra por palavra, ele quebra entre os espaços e identifica
a letra inicial de cada.

 - O método 'nome.strip()' vai remover todos os espaços inúteis dentro da cadeia, ou seja, os que estão antes e depois
da cadeia, mas nunca os que estão entre.

 - O método 'nome.rstrip()' funciona de forma semelhante, mas só remove os espaços no final da cadeia.

 - O método 'nome.lstrip()' funciona de forma semelhante, mas só remove os espaços no início da cadeia.

 - O método 'nome.split()' vai dividir a cadeia de caracteres em substrings por seus espaços. Podendo ser
utilizado com outros separados também. Não podendo ser usado em listas.

 - Temos também o método '"-".join(frase)' que serve para juntar as substrings feitas pelo 'split()', por exemplo. Nesse caso
irá junta-las com traços.

 - O método 'slice(start, end, step)' retorna um objeto da fatia.

 - O método '.pop()' pega o último elemento de uma lista.

 O operador "in" serve também para fazer verificações.
 Exemplo: 'Curso' in frase    ==> Ele irá me retornar true ou false, se existir ou não.



'''

# Exemplos de fatiamento de string

frase = '   Curso em Vídeo Python  ️'

print(frase)

print('ex1: ', frase[11])

print('ex2: ', frase[5:13])

print('ex3: ', frase[3::2])

print('ex4: ', frase[:13])

print('ex5: ', frase[1:])

print('ex6: ', len(frase))

print('ex7: ', 'Há {} "o" na frase'.format(frase.count('o')))

print('ex8: ', 'foi encontrado {} "em", na frase'.format(frase.find('em')))

print('ex9: ', frase.replace('em', 'chupa'))

print('ex10: ', frase.upper())

print('ex11: ', frase.lower())

print('ex12: ', frase.lower().find('e'))

print('ex13: ', frase.capitalize())

print('ex14: ', frase.title())

print('ex15: ', frase.strip())

print('ex16: ', frase.rstrip())
print('ex17: ', frase.lstrip())

print('ex18: ', frase.split()) # O elemento passado dentro se refere ao que esta fazendo a separação da frase, se estiver separada por espaços, basta deixar ele vazio.

dividido = frase.split()
print(','.join(dividido))

print('ex19: ', '-.-'.join(frase))

print('ex20: ', '-'.join(frase).lstrip())

aplEsp = ' '.join(frase) + ' '
print(f'ex21 aplicando espaços com "join", {aplEsp}')

print('ex22: ', 'Curso' in frase)

if 'Curso' in frase:
    print('Dá play aí!!!')



























