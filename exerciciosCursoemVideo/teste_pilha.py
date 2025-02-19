expre = str(input('Digite uma expressão: \n'))


def verificar_paridade(expre):
   # Mapear aberturas e fechamentos
   pares = {')': '(', ']': '[', '}': '{'}
   pilha = []

   for caractere in expre:
       if caractere in "([{":
           # Empilha aberturas
           pilha.append(caractere)
           print(pilha)
       elif caractere in ")]}":
           print(pilha)
           # Verifica se há correspondência na pilha
           if not pilha or pilha.pop() != pares[caractere]:
               print(pilha)
               return False  # Parêntese de fechamento sem correspondente
   # Verifica se sobram aberturas
   return len(pilha) == 0


expressao1 = "{[()()]}"  # Válida
expressao2 = "{[(])}"    # Inválida
expressao3 = "([{}])"    # Válida
expressao4 = "({[}"      # Inválida

print(verificar_paridade(expressao1), 'expressão 1')
print(verificar_paridade(expressao2), 'expressão 2')
print(verificar_paridade(expressao3), 'expressão 3')
print(verificar_paridade(expressao4), 'expressão 4')
print(verificar_paridade(expre), 'expre')


