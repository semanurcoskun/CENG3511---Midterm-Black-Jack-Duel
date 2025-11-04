CENG 3511 AI Midterm Project: "Blackjack Duel"

1. Project Definition

This project was developed for the CENG 3511 Artificial Intelligence course, fulfilling the "AI Opponent for a Turn-Based Game" requirement by using both Rule-Based and ML Agent methods.

The game is a 1-v-1, turn-based card duel based on the rules of Blackjack. However, there is no "Dealer" or "House"; the AI acts as a direct opponent. To ensure a fair match, both the human and the AI start with the same observable environment (e.g., the human can see one of the AI's cards, and the AI's logic accounts for the human's visible card).

Game Title: Blackjack Duel

Objective: The human player or the AI opponent attempts to get the highest score without exceeding 21.

Win Condition: The game is a "first to 3 points" match.

A normal win (having a higher score) grants 1 point.

A "Blackjack" (a 2-card 21 on the initial deal) grants 2 points.

2. Artificial Intelligence Design

The AI opponent is a Hybrid AI, combining both a Rule-Based agent and a Machine Learning agent. The AI's logic switches between these two modes depending on the game state.

Rule-Based Mode (Safe): This is the AI's default behavior. It follows a simple, hard-coded rule: if its hand value is 16 or less, it will always 'Hit.' If its value is 17 or more, it will 'Stand.'

ML-Based Mode (Aggressive/Risk-Taking): This mode is triggered when the AI is in a losing position. For example, if the human player 'Stands' with a score of 18, and the AI has 17, the simple rule would be to 'Stand' and accept the loss. Instead, the Hybrid AI detects this losing state and consults its trained Machine Learning model to make a more complex, risk-based decision on whether to 'Hit' or 'Stand'.

3. Development Process and Technologies Used

The project is architected into three main Python files to ensure a clean separation of concerns.

Technologies:

Python: The core programming language.

Pygame: Used to create the graphical user interface (GUI), render cards and buttons, and handle user input.

Pandas: Used to structure the 100,000 simulated hands into a clean DataFrame for training.

Scikit-learn (sklearn): Used to train the DecisionTreeClassifier (the ML model).

Joblib: Used to save the trained ML model to a file (.joblib) and load it back into the main game.

Project Files

blackkjack.py (The Game Engine)

This file contains the fundamental OOP logic for the game.

It defines the Card, Deck, and Player classes.

It handles all game rules, state, and card-value calculations (including the logic for Aces).

training.py (The AI Trainer)

This script is run only once to train and create the ML model file.

It defines a "teacher" bot (get_basic_strategy_move), which is an expert Rule-Based agent.

It simulates 100,000 hands using this bot to generate training data.

It uses pandas and scikit-learn to train a DecisionTreeClassifier on this data.

The final trained "brain" is saved as blackjack_model.joblib.

main.py (The Main Executable)

This is the main script that the user runs to play the game.

It initializes the pygame window, loads the game engine from blackkjack.py, and loads the trained AI "brain" from blackjack_model.joblib.

It contains the main game loop, manages the "First to 3" score, and controls the turn-based state.

It implements the get_hybrid_ai_move function, which contains the logic for switching between the Rule-Based and ML-Based modes.

4. How to Run

Install Dependencies:

pip install pygame pandas scikit-learn


Train the AI:
You must run the training script once to generate the blackjack_model.joblib file.

python training.py


Play the Game:
Once the model file is created, you can run the main game.

python main.py
