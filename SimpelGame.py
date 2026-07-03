import random
print("-----------------*****--------------------")
print("----welcome to game Rock paper scissors----")
print("\n")
print("rock🪨   paper📃  scissors✂️ ") 
scorePlayer=0
scoreComputer=0
randomNumber= random.randint(1,3)
if randomNumber==1:
   moveComputer="rock"
elif randomNumber==2:
    moveComputer= "paper"
else :
    moveComputer="scissors"
player=input("player :")
player = player.lower()
while True:
    print(f"move cumputer :{moveComputer}")
    if (player == moveComputer ):
     print("a tie occurred!")
     print(f"scores: player = {scorePlayer} computer={scoreComputer}")
    elif (player=="rock" and moveComputer =="paper") or (player=="paper" and moveComputer=="scissors" or (player=="scissors" and moveComputer=="roke")):
     scoreComputer+=1
     print("computer is win!")
     print(f"scores: player = {scorePlayer} computer={scoreComputer}")
    elif ((player=="rock" and moveComputer=="scissors") or (player=="paper" and moveComputer=="rock") or (player=="scissors" and moveComputer=="paper")):
     scorePlayer+=1
     print("Excellent!")
     print("player is win!")
     print(f"scores: player = {scorePlayer} computer={scoreComputer}")
    else:
      print("something is wrong!!!")
    if not (scoreComputer<5 and scorePlayer<5):
        break
    player = input("player :")
    player = player.lower()
    randomNumber= random.randint(1,3)
    if randomNumber==1:
     moveComputer="rock"
    elif randomNumber==2:
     moveComputer= "paper"
    else :
     moveComputer="scissors"
    

print("End of the game")   
    
