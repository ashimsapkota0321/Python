import random 

computer_choice = random.randint(1,5)

choice = 0

while True:
    if choice < 3:
        user_choice = int(input("Guess the number: "))
        if computer_choice == user_choice:
            print("Congratulations. You guess the number.")
            break
        elif computer_choice < user_choice:
            print("Too High")
            choice += 1
        elif computer_choice > user_choice:
            print("Too Low")
            choice += 1
        else:
            print("Invalid input.")
    else:
        print("You didn't find the number. Limit exceed.")
        break
        
