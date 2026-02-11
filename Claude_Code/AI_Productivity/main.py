import random

def cursed_guesser():
    secret = random.randint(1, 100)
    attempts = 0
    insults = [
        "Bro really?", "That's tragic.", "My grandma guesses better.",
        "You good?", "This is painful to watch.", "404: brain cells not found",
        "I'm losing IQ just watching this.", "Wow. Just… wow."
    ]

    print("I'm thinking of a number 1–100.")
    print("You have infinite attempts… unfortunately.\n")

    while True:
        try:
            guess = int(input("→ Your guess: "))
            attempts += 1

            if guess == secret:
                print(f"\nFinally. Took you {attempts} tries. I'm disappointed.")
                break
            elif guess < secret:
                print("Too low.", random.choice(insults))
            else:
                print("Too high.", random.choice(insults))

            if attempts % 5 == 0:
                print(f"(hint: it's still not {guess})")

        except ValueError:
            print("That's not even a number. Impressive.")

if __name__ == "__main__":
    cursed_guesser()
