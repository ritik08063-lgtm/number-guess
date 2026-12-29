import random
print("welcome to the number guessing game")
print("i am thinking of a number between 1 and 100")

print("\n please choose difficulty level:")
print("1. easy (10 chances)")
print("2. medium (5 chances)")
print("3. hard (3 chances)")

choice=input("\n enter a choice: ")
if choice == "1":
    level = "easy"
    chance = 10

elif choice == "2":
    level = "medium"
    chance = 5
elif choice =="3":
    level = "hard"
    choice = 3
else:
    print("invalid choice please select a choice to start the game")
    exit()

print(f"great you selected {level} difficulty")
print("lets start the game")

number = random.randint(1,100)
attempt=0
while attempt<chance:
    guess= int(input("enter a guess"))
    attempt+=1

    if guess == number:
     print(f"congratulations you selected right number in {attempt} attempts")
     break
    
    elif guess < number:
        print(f" incorrect the number is greater than {guess}")

    else:
        print(f" incorrect the number is smaller than {guess}")
    print(f"chahnce remaining {chance-attempt}")

else:
    print("\nGame Over! You ran out of chances.") 
