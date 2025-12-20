# hangman game
import random

list_of_words = ["numerics", "comparisons", "sufficient", "operations ", "supports",
                 "priority", "ascending", "representation", "integer", "conveniently",
                 "argument", "defined", "clarify", "code", "computing"]
hidden_word = str(random.choice(list_of_words)).lower()
guess_letters = []
max_rounds = 0
while True:
    print(str(guess_letters))
    print(f"ROUND-{max_rounds + 1}-")
    if len(guess_letters) == len(hidden_word):
        print("\n You find all the char in the word Congratulations")
        break
    for hidden_char in hidden_word:
        if hidden_char in guess_letters:
            print(hidden_char, end="")
        else:
            print("-", end="")
    input_char = input("\n Give a char").lower()
    if input_char == hidden_word:
        print("\n You find  the word Congratulations")
        break
    while not input_char.isalpha():
        input_char = input("Give an Alphabetical character pls").lower()
    while input_char.lower() in guess_letters:
        input_char = input("Give character which u didn't chose before").lower()
    total_chars = 0
    for x in hidden_word:
        if x == input_char:
            total_chars += 1
            guess_letters.append(x)
    max_rounds += 1
    if max_rounds == 10:
        print(f"Sorry u Lose!!!! the word was ->{hidden_word}")
        break
    print(f"The char {input_char} you gave there is {total_chars} times in the word")
