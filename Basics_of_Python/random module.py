import random

choices = ["rock","paper","scissor"]

computer = random.choice(choices)

player = None
while player not in choices:
    player = input ("rock, paper, scissor?: ").lower()

    print("Computer: " + computer)
    print()
    print("Player: " + player)
    print()

    if player == computer:
        print("Tie")

    elif player == "rock":
        if computer == "paper":
            print("Computer Wins")
        elif computer == "scissor":
            print("You WIN")

    elif player == "paper":
        if computer == "scissor":
            print("Computer Wins")
        elif computer == "rock":
            print("You WIN")

    elif player == "scissor":
        if computer == "rock":
            print("Computer Wins")
        elif computer == "paper":
            print("You WIN")

    play_again = input("Play agian? yes/no: ")
    if play_again != "yes":
        break

print("Bye")
