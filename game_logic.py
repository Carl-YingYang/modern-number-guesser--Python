import random  # 1. Mag I-import the Random Module


def start_game():

    print("--- WELCOME TO THE NUMBER GUESSING GAME ---")
    print("I am thinking of a number between 1 and 100.")

    # 2. Generate Random Number
    secret_number = random.randint(1, 100)
    attempts = 0

    # 3. LOOPS (While Loop)
    # This loop runs forever until we hit 'break'
    while True:
        try:
            # 4. Input & Validation
            user_input = input("Enter your guess: ")
            guess = int(user_input)
            attempts += 1

            # 5. CONDITIONALS (If/Else)
            if guess < secret_number:
                print("Too LOW! Try higher.")
            elif guess > secret_number:
                print("Too HIGH! Try lower.")
            else:
                print(f"BOOM! You got it in {attempts} attempts!")
                break  # Stops the loop because the game is won

        except ValueError:
            # Input Validation: If user types "apple" instead of "50"
            print("Error: Please enter a valid number.")


# Run the game
start_game()
