import random
phon = ["Apple", "Samsung", "Xiaomi","OPPO","Motorola","Pixel" ]
words = ["orange", "peach", "banana", "pear", "grape", "pineapple", "apple"]
prizes = ["АВТОМОБІЛЬ", "КОМП'ЮТЕР", "БАНАН", "МІЛЬЙОН ГРИВЕНЬ", "КАВОВАРКУ", "ПОДОРОЖ"]

while True:
    word = random.choice(words)
    guessed_letters = []
    attempts = 6
    print("\n--- НОВА ГРА ---")

    while attempts > 0:
        win = True
        for letter in word:
            if letter in guessed_letters:
                print(letter + " ", end="")
            else:
                print("_ ", end="")
                win = False
        print()

        if win:
            print(f"Вітаю! Ви виграли {random.choice(prizes)}! Загадане слово: {word}")
            break

        guess = input(f"\nЗалишилось спроб: {attempts}. Введіть літеру: ").lower()

        if guess in guessed_letters:
            print("Ви вже називали цю літеру!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Є така літера!")
        else:
            print("Такої літери немає.")
            attempts -= 1

    if attempts == 0:
        print("\nВи програли! Загадане слово було:", word)

    play_again = input("\nХочете зіграти ще раз? (Y/n): ").lower()
    if play_again != "y":
        print("Дякую за гру! До зустрічі!")
        break

