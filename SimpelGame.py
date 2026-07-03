import random

print("-----------------*****--------------------")
print("---- Welcome to Rock Paper Scissors ----")
print("rock🪨   paper📃   scissors✂️")

scorePlayer = 0
scoreComputer = 0

while True:
    player = input("player: ").lower()

    moveComputer = random.choice(["rock", "paper", "scissors"])
    print(f"computer move: {moveComputer}")

    if player == moveComputer:
        print("A tie occurred!")

    elif (player == "rock" and moveComputer == "scissors") or \
         (player == "paper" and moveComputer == "rock") or \
         (player == "scissors" and moveComputer == "paper"):
        print("Excellent! You win this round 🎉")
        scorePlayer += 1

    elif player in ["rock", "paper", "scissors"]:
        print("Computer wins this round 🤖")
        scoreComputer += 1

    else:
        print("Invalid input!")

    print(f"Scores → Player: {scorePlayer} | Computer: {scoreComputer}")

    if scorePlayer == 5 or scoreComputer == 5:
        break

print("Game Over 🏁")
