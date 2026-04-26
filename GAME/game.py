import random

# ----------- Stone Paper Scissors -----------
def play_sps():
    choices = ["stone", "paper", "scissors"]
    
    user = input("Enter your choice (stone/paper/scissors): ").lower()
    if user not in choices:
        print("Invalid choice!")
        return
    
    computer = random.choice(choices)
    
    print(f"Computer chose: {computer}")
    
    if user == computer:
        print("It's a tie!")
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("Computer wins!")


# ----------- Dice Roll Game -----------
def play_dice():
    input("Press Enter to roll the dice...")
    
    user_roll = random.randint(1, 6)
    computer_roll = random.randint(1, 6)
    
    print(f"You rolled: {user_roll}")
    print(f"Computer rolled: {computer_roll}")
    
    if user_roll > computer_roll:
        print("You win!")
    elif user_roll < computer_roll:
        print("Computer wins!")
    else:
        print("It's a tie!")


# ----------- Main Menu -----------
def main():
    while True:
        print("\n--- Game Menu ---")
        print("1. Stone-Paper-Scissors")
        print("2. Dice Roll Game")
        print("3. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            play_sps()
        elif choice == "2":
            play_dice()
        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Invalid option, try again.")


# Run the program
main()