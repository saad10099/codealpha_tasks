import random
from operator import indexOf

words = ["spy", "dictionary", "world", "python", "hangman"]

LIFE = 6
start = True

random_word = random.choice(words)
print(random_word)
random_word_in_list = []
guessed_words_in_list = []

guessed_word = ""

for letter in random_word:
    random_word_in_list.append(letter)

for letter in random_word:
    guessed_words_in_list.append("_")

while start:
    print(guessed_words_in_list)
    if LIFE == 0:
        print("lifes ended.")
        start = False
    elif random_word_in_list == guessed_words_in_list:
            print("you Won!")
            start = False
    else:
        input_of_letter = input("guess a letter:")
        if input_of_letter in random_word_in_list:
            for i,letter in enumerate(random_word):
                if letter == input_of_letter:
                    guessed_words_in_list[i] = letter
                else:
                    pass
        else:
            print(f"Letter Is Not In Word.Lost Life {LIFE}")
            LIFE -= 1
