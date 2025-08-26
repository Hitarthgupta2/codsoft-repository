import random

def play_game():

    user_score = 0
    computer_score = 0

    print(" Welcome to Rock, Paper, Scissors! ")
    print("Let's begin. The first one to win best of three rounds is the champion!")

    while True:

        prompt = "\nChoose your weapon (rock, paper, or scissors): "
        user_choice = input(prompt).lower()

        if user_choice not in ['rock', 'paper', 'scissors']:
            print("Invalid choice! Please type 'rock', 'paper', or 'scissors'.")
            continue 

        options = ['rock', 'paper', 'scissors']
        computer_choice = random.choice(options)

        print(f"\nYour choice: {user_choice.capitalize()}")
        print(f"Computer's choice: {computer_choice.capitalize()}")

        if user_choice == computer_choice:
            print("Result: It's a Tie! ")
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'scissors' and computer_choice == 'paper') or \
             (user_choice == 'paper' and computer_choice == 'rock'):
            print("Result: You Win this round!")
            user_score += 1
        else:
            print("Result: You Lose this round! ")
            computer_score += 1

        print("\n--- Current Score ---")
        print(f"You: {user_score} | Computer: {computer_score}")
        print("-----------------------")

        play_again = input("\nPlay another round? (yes/no): ").lower()
        if play_again != 'yes':
            print("\nThanks for playing!")
            break  

    print("\n Final Score")
    print(f"You: {user_score} | Computer: {computer_score}")
    if user_score > computer_score:
        print("Congratulations, you are the champion!")
    elif computer_score > user_score:
        print("The computer wins this time. Better luck next time!")
    else:
        print("It's a draw overall!")

play_game()