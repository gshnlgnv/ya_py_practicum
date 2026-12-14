from random import randint

number = randint(1, 100)

guess_title = 'Угадайте число от 1 до 100'
less_guess_text = 'Ваше число меньше того, что загадано'
more_guess_text = 'Ваше число больше того, что загадано'
guessed_text = 'Отличная интуиция! Вы угадали число :)'
try_again_text = 'Попробуй ещё'
enter_value_text = 'Введите число: '

print(guess_title)

while True:
    guess = int(input(enter_value_text))

    if guess < number:
        print(less_guess_text)
    elif guess > number:
        print(more_guess_text)
    else:
        print(guessed_text)
        break