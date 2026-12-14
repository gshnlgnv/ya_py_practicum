import time
from logo import print_logo

SHOW_LOGO_DELAY_TIME: float = 0.3
DEFAULT_DELAY_TIME: float = 0.4
WATER_LITERS = 1000
WATER_NORM = 30 # standard recommendation

greetings_text = 'Привет, это Фитнес-бот FitLife'
user_name: str = None
name_question: str = 'Давай познакомимся, как тебя зовут? '
user_age: int = None
age_question: str = 'Ага, записал! А сколько тебе полных лет? '
imt_text: str = 'Теперь нам надо рассчитать твой индекс ИМТ'
final_text: str = 'Расчёт готов!'
bye_text: str = 'Расчёт окончен. Будьте здоровы! '

# 1 greetings
# 2 ask name
# 3 ask age

print_logo(SHOW_LOGO_DELAY_TIME)
print(greetings_text)
print('\n')

time.sleep(DEFAULT_DELAY_TIME)

user_name = str(input(name_question))
user_age = int(input(age_question))

time.sleep(DEFAULT_DELAY_TIME)

user_weight: int = None
weight_question: str = 'Какой у тебя вес (напиши целое число)? '
user_height: float = None
tall_question: str = 'Какой у тебя рост (напиши в метрах, например 1.83)? '
bmi: float = None

print('\n')
print(imt_text)

time.sleep(DEFAULT_DELAY_TIME)

user_weight = int(input(weight_question))
user_height = float(input(tall_question))

bmi = round(user_weight / (user_height ** 2), 1) # расчёт индекса массы тела
water_ml = user_weight * WATER_NORM
water_l = water_ml / WATER_LITERS

time.sleep(DEFAULT_DELAY_TIME)

print(final_text)

time.sleep(DEFAULT_DELAY_TIME)

print('Отчет для пользователя: ', user_name, '(', user_age, ' лет )' )
print('Твой Индекс Массы Тела: ', bmi)
print('Норма воды в день, л: ', water_l)

print('\n')
time.sleep(DEFAULT_DELAY_TIME)
print(bye_text)
print_logo(SHOW_LOGO_DELAY_TIME)
