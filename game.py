# Rock, Paper, Scissors Game
import random  # Import random module

# List of valid choices
choices = ['rock', 'paper', 'scissors']

# Score variables
user_score = 0
computer_score = 0

# Round counter
rounds_number = 1

print("🎮 Welcome to Rock, Paper, Scissors! 🎮")

# Game loop
while True:
    print(f"\n--- Round {rounds_number} ---")
    print("Choices: rock 🪨 | paper 📄 | scissors ✂️")

    user_choice = input("Your choice: ").lower()

    # Check for invalid input
    if user_choice not in choices:
        print("❌ Invalid choice! Please try again.")
        continue  # Skip this round

    # Computer makes a random choice
    computer_choice = random.choice(choices)
    print(f"You chose {user_choice}, computer chose {computer_choice}.")

    # Check for tie
    if user_choice == computer_choice:
        print("It's a tie! 🤝")

    # User win conditions
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        print("You win this round! 🎉")
        user_score += 1

    # Computer wins
    else:
        print("Computer wins this round! 💻")
        computer_score += 1

    # Display score after each round
    print(f"Score → You: {user_score} | Computer: {computer_score}")

    # Ask to continue
    play_again = input("Do you want to play another round? (yes/no): ").lower()
    if play_again != 'yes':
        break

    rounds_number += 1

# Final result
print("\n🎯 Final Score")
print(f"You: {user_score} | Computer: {computer_score}")
print("-----------------")

if user_score > computer_score:
    print("🏆 Congratulations! You are the overall winner!")
elif user_score < computer_score:
    print("🤖 Computer wins overall! Better luck next time!")
else:
    print("🤝 It's an overall tie! Well played!")

print("Thanks for playing! 👋")
