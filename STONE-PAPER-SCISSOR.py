import random
choices = ["STONE", "PAPER", "SCISSOR"]
computer_choice = random.choice(choices)
print("Possible choices:", choices)
select_your_choice = input("Enter your choice here: ").upper()
if select_your_choice not in choices:
    print("Invalid choice! Please enter Stone or Paper or Scissor")
else:
    print("\nComputer Choice:", computer_choice)
    print("Your Choice:", select_your_choice)

    if select_your_choice == computer_choice:
        print("It's a Draw!")

    elif select_your_choice == "STONE":
        if computer_choice == "PAPER":
            print("Computer Wins! (Paper beats Stone)")
        elif computer_choice == "SCISSOR":
            print("You Win! (Stone beats Scissor)")

    elif select_your_choice == "PAPER":
        if computer_choice == "SCISSOR":
            print("Computer Wins! (Scissor beats Paper)")
        elif computer_choice == "STONE":
            print("You Win! (Paper beats Stone)")

    elif select_your_choice == "SCISSOR":
        if computer_choice == "STONE":
            print("Computer Wins! (Stone beats Scissor)")
        elif computer_choice == "PAPER":
            print("You Win! (Scissor beats Paper)")


