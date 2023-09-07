import random
import os


word_list = ["auto", "občan", "notebook", "Švýcarsko", "příkop", "škarpa", "patník", "bublina", "okno", "list", "oko", "tužka"]
word = random.choice(word_list)
lives = 7
guessed_letters = set()

while True: 
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Zbývá životů: ", lives)
    if lives <= 0:
        print("Prohrál jsi!")
        input()
        break
    for letter in word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    if len(guessed_letters) == len(word):
        print()
        print("Vyhrál jsi!")
        input()
        break
    print()

    while True:
        userInput = input("Zadejte písmeno: ").lower()
        if len(userInput) == 1:
            break
        elif userInput == "ex" or userInput == "exit":
            exit()
        else:
            print("Zadejte pouze jedno písmeno!")

    if userInput in word:
        guessed_letters.add(userInput)
    else: 
        lives -= 1