words = ('palavras', 'jogo','programar','bola','pular','loteamento','lista')

for word in words:
    print(f'\nNa palavra {word.upper()} temos ', end='')
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f'{letter}', end='')