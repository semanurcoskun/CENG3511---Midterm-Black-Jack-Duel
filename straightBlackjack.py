import random


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = self._getvalue()

    def _getvalue(self):
        if self.rank in ["J", "Q", "K"]:
            return 10
        elif self.rank == "A":
            return 11
        else:
            return int(self.rank)

    def __repr__(self):
        return f"{self.suit} {self.rank}"


class Deck:
    def __init__(self):
        self.cards = []
        self.build()
        self.shuffle()

    def build(self):
        suits = ["hearts", "diamonds", "spades", "clubs"]
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)

    def dealCards(self):
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            print("Deck is empty, reshuffling...")
            self.build()
            self.shuffle()
            return self.cards.pop()


class BlackJackGame:
    def __init__(self):
        self.deck = Deck()
        self.player_hand = []
        self.dealer_hand = []
        self.game_over = False

    def calc_handValue(self, hand):
        value = 0
        num_aces = 0
        for card in hand:
            value += card.value
            if card.rank == "A":
                num_aces += 1
        while value > 21 and num_aces > 0:
            value -= 10
            num_aces -= 1
        return value

    def deal_initial_cards(self):
        self.player_hand.append(self.deck.dealCards())
        self.dealer_hand.append(self.deck.dealCards())
        self.player_hand.append(self.deck.dealCards())
        self.dealer_hand.append(self.deck.dealCards())

    def get_game_state(self):
        player_value = self.calc_handValue(self.player_hand)
        dvisible_card = self.dealer_hand[1]  # 0'i almiyoruz çünkü queue kullanılıyor
        dealer_value = dvisible_card.value

        if dvisible_card.rank == "A":
            dealer_value = 11
        return {
            "player_value": player_value,
            "dealer_value": dealer_value,
            "player_hand": self.player_hand,
            "dealer_hand": self.dealer_hand,
        }

    def player_hit(self):
        self.player_hand.append(self.deck.dealCards())
        player_value = self.calc_handValue(self.player_hand)

        if player_value > 21:
            self.game_over = True
            return "BUST"
        return "OK"

    def dealer_play(self):
        dealer_value = self.calc_handValue(self.dealer_hand)
        while dealer_value < 17:
            self.dealer_hand.append(self.deck.dealCards())
            dealer_value = self.calc_handValue(self.dealer_hand)

        self.game_over = True
        return dealer_value

    def check_winner(self):
        player_value = self.calc_handValue(self.player_hand)
        dealer_value = self.calc_handValue(self.dealer_hand)

        if player_value > 21:
            return "DEALER"
        if dealer_value > 21:
            return "PLAYER"

        if player_value == dealer_value:
            return "TIE."
        elif player_value > dealer_value:
            return "PLAYER"
        else:
            return "DEALER"


if __name__ == "__main__":
    player = input("Enter your name: ")
    pscore = 0
    dscore = 0
    print(f"Welcome, {player}! First one to get 3 points wins.")

    while pscore < 3 and dscore < 3:
        print("\n" + "-" * 30)
        print(f"SCORE: {player}: {pscore} | Dealer: {dscore}")
        print("Starting new hand...")
        print("=" * 30)

        game = BlackJackGame()
        game.deal_initial_cards()
        hand_over = False
        winner = None

        while not hand_over:
            state = game.get_game_state()
            print("\n" + "-" * 20)
            print(f"Your hand: {state['player_hand']} (Value: {state['player_value']})")
            print(
                f"Dealer's visible card: [{state['dealer_hand'][1]}] (Value: {state['dealer_value']})"
            )

            if state["player_value"] == 21:
                print("BLACKJACK!")
                game.dealer_play()
                winner = "player_blackjack"
                hand_over = True
                break

            choice = input("What's your move? Hit or Stand: ").lower()

            if choice == "hit":
                result = game.player_hit()
                if result == "BUST":
                    print("\n" + "-" * 20)
                    print(
                        f"New Hand: {game.player_hand} (Value: {game.calc_handValue(game.player_hand)})"
                    )
                    print("BUST! You got over 21, you lose this hand.")
                    winner = "DEALER"
                    hand_over = True
                    break
            elif choice == "stand":
                print("You stopped...")
                game.dealer_play()
                hand_over = True
                break
            else:
                print("Enter a valid option.")

        if winner is None:
            winner = game.check_winner()

        print("\n" + "Hand Results:")
        print(
            f"Your hand: {game.player_hand} (Value: {game.calc_handValue(game.player_hand)})"
        )
        print(
            f"Dealer's hand: {game.dealer_hand} (Value: {game.calc_handValue(game.dealer_hand)})"
        )

        if winner == "player_blackjack":
            print("Blackjack! You get 2 points.")
            pscore += 2
        elif winner == "PLAYER":
            print("You won this hand. +1 point.")
            pscore += 1
        elif winner == "DEALER":
            print("Dealer won this hand. +1 point fofr dealer.")
            dscore += 1
        elif winner == "TIE.":
            print("It's a tie. No points.")

print("\n" + "-" * 30)
print("Match over!")
print(f"Final Score: {player}: {pscore} | Dealer: {dscore}")
if pscore >= 3:
    print(f"Congratulations {player}, you won the match!")
else:
    print("The Dealer won the match. Better luck next time!")
