import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib
from blackkjack import Card, Deck, Player


def get_basic_strategy_move(player_value, dvisible_value):
    if player_value >= 17:
        return "stand"
    if player_value <= 11:
        return "hit"
    if player_value == 12:
        if dvisible_value >= 4 and dvisible_value <= 6:
            return "stand"
        else:
            return "hit"
    if player_value >= 13 and player_value <= 16:
        if dvisible_value >= 2 and dvisible_value <= 6:
            return "stand"
        else:
            return "hit"
    return "stand"


def generate_move(num_hands):
    data = []
    print(f"Generating {num_hands} hands for training data")
    deck = Deck()

    for i in range(num_hands):
        player = Player("player")
        dealer = Player("dealer")

        if len(deck.cards) < 10:
            deck = Deck()

        player.add_card(deck.deal_card())
        dealer.add_card(deck.deal_card())
        player.add_card(deck.deal_card())
        dealer.add_card(deck.deal_card())

        pvalue = player.hand_value
        dvalue = dealer.hand[1].value  # visible card
        if dealer.hand[1].rank == "A":
            dvalue = 11

        if pvalue < 21:
            action = get_basic_strategy_move(pvalue, dvalue)
            data.append([pvalue, dvalue, action])

    print("Data generation completed.")
    return data


if __name__ == "__main__":
    training_data = generate_move(100000)
    df = pd.DataFrame(training_data, columns=["pvalue", "dvisible", "action"])
    X = df[["pvalue", "dvisible"]]
    Y = df["action"]
    print("Training the Decision Tree model...")
    ai_model = DecisionTreeClassifier(max_depth=10, random_state=42)
    ai_model.fit(X, Y)
    print("Model training completed.")
    model_filename = "blackjack_model.joblib"
    joblib.dump(ai_model, model_filename)
    print("\n" + "-" * 30)
    print(f"AI has been trained and saved to {model_filename}")
