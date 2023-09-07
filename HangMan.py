import random
import os

#, "občan", "notebook", "Švýcarsko", "příkop", "škarpa", "patník", "bublina", "okno", "list", "oko", "tužka"
word_list = ["auto"]
word = random.choice(word_list)
lives = 10
guessed_letters = set()
print("Délka slova je: ", len(word))

while True: 
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Zbývá životů: ", lives)
    for letter in word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()
    userInput = input("Zadejte písmeno: ")
    if userInput in word:
        guessed_letters.add(userInput)
    else: 
        lives -= 1
        if lives <= 0:
            break