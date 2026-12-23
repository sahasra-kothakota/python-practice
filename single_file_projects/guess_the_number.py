import random
print("")
print("welcome to the NUMBER GUESSING GAME!")
print("I'm thinking of a number between 1 and 100.\n")

while True:
    difficulty = input("Choose a dificulty.Type 'easy' or 'hard': ").lower()
    if difficulty == "easy":
        attempts = 10
        print (f"You have {attempts} attempt/s left\n")
        break
    elif difficulty == "hard":
        attempts = 5
        print (f"You have {attempts} attempt/s left\n")
        break
    else:
        print("ERROR.Did you spell it right?\n")

number = random.randint(1,100)

def num_guess():
    global attempts
    guess =int(input("Make a guess: "))
    
    if guess > number:
        print("Too High")
        attempts -= 1
        print (f"You have {attempts} attempt/s left\n")
    elif guess < number:
        print("Too Low")
        attempts -= 1
        print (f"You have {attempts} attempt/s left\n")
    else:
        print(f"Good job you WON! The answer was {number} and you had {attempts} attempt/s left!")
        return True

while attempts > 0:
    game_won = num_guess()
    if game_won:
        break
    if attempts == 0 and not game_won:
        print(f"GAME OVER you ran out of attempts.The number was {number}")