import random

def roll_dice():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)
    return roll
while True:
    players = input("enter number of players(2-4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            
            break
        else:
            print("please enter a number between 2 and 4")
    else:
        print("invalid input. please enter a number between 2 and 4")

max_score = 30
scores = [0 for _ in range(players)]

while max(scores) < max_score:

    for i in range(players):
        print(f"Player {i + 1}'s turn. Current score: {scores[i]}")
        current_score = 0
        while True:
            should_continue = input("press enter to roll the dice or type 'quit' to exit: ").lower()
            if should_continue == 'quit':
                print("Thanks for playing! Goodbye!")
                break

            value = roll_dice()
            if value == 1:
                print("You rolled a 1! No points this turn.")
                break
            else:
                current_score += value
                print(f"You rolled a {value}. Your total score is now {current_score}.")
            print("Your current turn score is:", current_score)

        scores[i] += current_score
        print(f"Player {i + 1}'s total score is now {scores[i]}.\n")      

max_score = max(scores)
winners = scores.index(max_score) + 1
print(f"Player {winners} wins with a score of {max_score}! Congratulations!")
