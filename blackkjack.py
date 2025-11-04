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
        self.cards.clear()
        suits = ["hearts", "diamonds", "spades", "clubs"]
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)

    def deal_card(self):
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            print("Deck is empty, reshuffling...")
            self.build()
            self.shuffle()
            return self.cards.pop()


class Player:  # goes for both you and ai
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.hand_value = 0
        self.is_standing = False
        self.is_busted = False

    def add_card(self, card):
        self.hand.append(card)
        self.calcHand_value()

    def calcHand_value(self):
        value = 0
        num_aces = 0
        for card in self.hand:
            value += card.value
            if card.rank == "A":
                num_aces += 1

        while value > 21 and num_aces > 0:
            value -= 10
            num_aces -= 1

        self.hand_value = value

        if self.hand_value > 21:
            self.is_busted = True

        return self.hand_value

    def clear_hand(self):
        self.hand = []
        self.hand_value = 0
        self.is_standing = False
        self.is_busted = False
