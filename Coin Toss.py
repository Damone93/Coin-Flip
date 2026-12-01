import random

# Generate coin toss
coin_sides = ["Heads", "Tails"]
attempts = 0

print("Welcome to the Coin Toss game")

# Game loop
while True:
    # Main menu for user guess
    user_guess = (input("Heads or Tails?\nOr type quit to exit\n").strip().title())
        
    # A way to quit the game
    if user_guess == "Quit":
        print("Thanks for playing")
        break
    
    # A way to catch non-valid input
    if user_guess not in coin_sides:
        print("Invalid input. Please type Heads or Tails")
        continue
    
    # Coin toss and result
    result = random.choice(coin_sides)
    print(f"The coin landed on {result}")

    # Check if guess was correct or not
    if user_guess == result:
        attempts += 1
        print(f"Correct. You took {attempts} attempts")
        attempts = 0
    else:
        attempts += 1
        print(f"Incorrect. This is attempt {attempts}\nTry again")