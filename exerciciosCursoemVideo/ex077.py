'''
    Crie um programa que tenha uma tupla com várias palavras (não usar acentos).
    Depois disso, vocÊ deve mostrar, para cada palavra, quais são as suas vogais.
'''

import re

wordList = ('monstro', 'abelha')
#vowels = ('a','e','i','o','u')

for vow in range(0, len(wordList)):
#    cutWords = wordList[vow].split(vowels, len(wordList[vow]))
    cutWords = re.split('a|e|i|o|u', wordList[vow]).strip()
    print(cutWords)
