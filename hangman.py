import random
while True:
    correct_guess = 0
    incorrect_guess = 0
    words = ['python', 'coding', 'programming', 'laptop', 'computer']
    word = random.choice(words)
    guessed_word = ["_"] * len(word)
    no_of_wrong_guesses_left = 6
    guessed_letters = []
    while no_of_wrong_guesses_left > 0 and "_" in guessed_word:
        print("Word:", " ".join(guessed_word))
        guess = input("Enter a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid guess, try again!")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
        guessed_letters.append(guess)
        if guess in word:
            correct_guess += 1
            print("Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

        else:
            incorrect_guess += 1
            no_of_wrong_guesses_left -= 1
            print("Incorrect guess!")

        print("Wrong guesses left:", no_of_wrong_guesses_left)
        print()

    if "_" not in guessed_word:
        print("You won!")
        print(f"you have guessed the word {word} correctly")
    else:
        print("You lost!")
        print("The word was:", word)
    print("no.of.correct guesses done = ",correct_guess)
    print("no.of.incorrect guesses done = ",incorrect_guess)
    
    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break    

