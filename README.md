# PIG Dice Game (Command-Line)

## Description:
A command-line implementation of the classic dice game "Pig" in Python. Players take turns rolling a single six-sided die, accumulating points, with the goal of being the first to reach a target score. However, the risk of rolling a '1' means losing all points accumulated in that turn!

## Rules of the Game:
1.  **Number of Players:** 2 to 4 players.
2.  **Objective:** Be the first player to reach or exceed a total score of 30.
3.  **Taking a Turn:**
    *   On a player's turn, they repeatedly roll a single six-sided die.
    *   **If a 1 is rolled:** The player's turn immediately ends. They score 0 points for that turn, and any points accumulated during that turn are lost. The turn passes to the next player.
    *   **If any other number (2-6) is rolled:** The number is added to their *current turn score*. The player then has the option to roll again.
4.  **Ending a Turn:** A player's turn ends either by rolling a 1 (losing all current turn points) or by choosing to exit the entire game (via typing 'quit'). If a turn ends without rolling a 1, the *current turn score* is added to the player's *total score*. 
5.  **Winning:** The game continues until a player's *total score* reaches or exceeds 30. That player is declared the winner.

## How to Play:

### 1. Setup:
*   Ensure you have Python installed. No external libraries are required for this game.

### 2. Running the Application:
*   Execute the script from your terminal: `python pig.py`
*   You will be prompted to enter the number of players (2-4).

### 3. Interaction During Gameplay:
*   The game will guide each player through their turn.
*   When it's your turn, you will be prompted to "press enter to roll the dice or type 'quit' to exit:".
*   Press `Enter` to roll the dice.
*   If you roll a 1: Your turn ends immediately. You score 0 points for that turn, and any points accumulated during that turn are lost. The turn passes to the next player.
*   If you roll a number between 2 and 6: That number is added to your *current turn score*. You will then see your "Your total score is now {current_score}." (this refers to your current turn's accumulated score). You can continue pressing `Enter` to roll again, accumulating more points for your current turn.
*   If you type `quit`: The entire game ends immediately, and a winner is declared based on the current total scores.

## Visualization (Conceptual Game Flow):

```
Start Game
  |
  V
Input Number of Players (2-4)
  |
  V
Initialize Scores for all Players
  |
  V
Loop until a Player reaches 30 points:
  |
  +--- For each Player:
  |       |
  |       V
  |     Player's Turn (Current Turn Score = 0)
  |       |
  |       +--- Loop while Player rolls (not 'quit' or '1'):
  |       |       |
  |       |       V
  |       |     Roll Dice
  |       |       |
  |       |       +--- If Roll == 1:
  |       |       |       Set Current Turn Score = 0
  |       |       |       Break Turn Loop (next player)
  |       |       +
  |       |       +--- Else (Roll is 2-6):
  |       |               Add Roll to Current Turn Score
  |       |               Display Current Turn Score
  |       |               Prompt to Roll Again or Quit
  |       +
  |       V
  |     Add Current Turn Score to Player's Total Score
  |     Display Player's Total Score
  |
  V
Declare Winner
```

## Energies & Motivations:

The PIG Dice Game project encapsulates the pure joy of simple, interactive gaming. Its energy comes from the straightforward fun of chance, strategic decision-making (albeit simplified in this version), and friendly competition. It serves as an excellent example of a basic yet engaging application that can be built with fundamental Python concepts. The motivation is to provide an accessible and easily understandable game that can be played in a terminal, highlighting how basic programming constructs can create enjoyable user experiences. It's a testament to the power of simplicity and interactivity in software development.
