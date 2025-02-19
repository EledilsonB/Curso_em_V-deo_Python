from random import randint

randomNums = (
    randint(1, 10), randint(1, 10), randint(1, 10),
    randint(1, 10), randint(1, 10)
)

print('Os valores sorteados foram: ', end=' ')

for n in randomNums:
    print(f'{n}', end=' ')

print(f'\nO maior valor sorteado foi {max(randomNums)}')
print(f'O maior valor sorteado foi {min(randomNums)}')