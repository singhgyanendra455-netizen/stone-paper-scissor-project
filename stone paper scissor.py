import random

#function to get computer choice 
def get_computer_choice():
    choices  =["stone","paper","scissor"]
    return random.choice(choices)

#function to decide winner
def decide_winner(user,computer):
    if user == computer:
        return "it's a tie!"
    elif (user == "stone" and computer == "scissor") or \
          (user == "paper" and computer == "stone") or \
          (user == "scissor" and computer == "paper"):
          return "YOU WIN!"
    else:
         return "COMPUTER WINS!"
    
    #function to play a round
def play_game():
    user = input("enter stone / paper/ scissor:").lower()

    if user not in ["stone","paper","scissor"]:
        print("Invalid choice!Try again.")
        return 
    
    computer = get_computer_choice()
    print("computer chose:",computer)
    result = decide_winner(user,computer)
    print(result)

    # main menu function
def menu():
    while True:
        print("\n--- stone paper scissor ---")
        print("1. PLAY GAME")
        print("2.EXIT GAME")
        choice = input("enter your choice:")

        if choice =="1":
            play_game()
        elif choice == "2":
            print("THANKS FOR PLAYING!")
            break
        else:
            print("INVALID CHOICE! TRY AGAIN.")
# run the program
if __name__ =="__main__":
     menu()     


