import random


Dialog = float(input("Привет, меня зовут Джо ( 1 - Продолжить диалог, 2 - Пропустить диалоги )"))

if Dialog ==  2:
    print("Вы пропустили диалог")
else:
    Dialog1 = input("Как вас зовут? ")
    print("Приятно познакомится, тогда переходим к играм")

print('Ваша задача собрать 500 монет ')

print("Первая игра на удачу выпадет рандомное число от 1 до 5 (1 - 50 монет, 2 - 100 монет, 3 - 150 монет, 4 - 200 монет, 5 - 250 монет )")

monet = 0
Io = random.uniform(1, 5)

if Io == 1:
    print("Вы получили 50 монет ")
    o = monet + 50
elif Io == 2:
    print("Вы получили 100 монет ")
    o = monet + 100
elif Io == 3:
    print("Вы получили 150 монет ")
    o = monet + 150
elif Io == 4:
    print("Вы получили 200 монет ")
    o = monet + 200
elif Io == 5:
    print("Вы получили 250 монет")
    o = monet + 250

Lo = input("Поздравляю, чтоб посмотреть сколько у вас монет напишите 1  ")

if Lo == 1:
    print("У вас монет")
else:
    print("Переходим на вторую игру")

print("Игра: Угадай число от 1 до 10")
number = random.randint(1, 10)

guess1 = int(input("Попытка 1: Введи число: "))

if guess1 == number:
    print("Ты угадал с первой попытки!")
elif guess1 < number:
    print("Слишком маленькое.")
else:
    print("Слишком большое.")

guess2 = int(input("Попытка 2: Введи число: "))

if guess2 == number:
    print("Ты угадал со второй попытки!")
elif guess2 < number:
    print("Слишком маленькое.")
else:
    print("Слишком большое.")

guess3 = int(input("Попытка 3: Введи число: "))

if guess3 == number:
    print("Ты угадал с третьей попытки!")
else:
    print(f"Ты проиграл. Загаданное число было {number}.")

print("")

print("Игра: Камень, ножницы, бумага")

print("Выбери: 1 — Камень, 2 — Ножницы, 3 — Бумага")

player = int(input("Твой выбор: "))

bot = random.randint(1, 3)

options = ["Камень", "Ножницы", "Бумага"]

print(f"Ты выбрал: {options[player - 1]}")

print(f"Бот выбрал: {options[bot - 1]}")

if player == bot:
    print("Ничья!")
elif (player == 1 and bot == 2) or (player == 2 and bot == 3) or (player == 3 and bot == 1):
    print("Ты победил!")
else:
    print("Ты проиграл.")
