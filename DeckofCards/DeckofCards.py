# Elijah Figaro
# CIS 261
# Deck of Cards

import random
from typing import List, Optional

class Card:
    """Represents a single playing card."""
    def __init__(self, rank: str, suit: str) -> None:
        self.rank = rank
        self.suit = suit

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"

class Deck:
    """Represents a deck of 52 playing cards."""
    RANKS = ['Ace'] + [str(n) for n in range(2, 11)] + ['Jack', 'Queen', 'King']
    SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']

    def __init__(self) -> None:
        # _cards is the internal list; deck is exposed as a property
        self._cards: List[Card] = [Card(rank, suit) for suit in self.SUITS for rank in self.RANKS]

    @property
    def deck(self) -> List[Card]:
        """Returns the internal list of cards."""
        return self._cards

    def shuffle(self) -> None:
        """Shuffles the deck in place."""
        random.shuffle(self._cards)

    def deal(self) -> Optional[Card]:
        """Deals (removes and returns) the top card. Returns None when deck is empty."""
        if not self._cards:
            return None
        return self._cards.pop(0)

    def count(self) -> int:
        """Returns the number of cards remaining in the deck."""
        return len(self._cards)

def main() -> None:
    deck = Deck()
    print("Card Dealer\n")
    deck.shuffle()
    print("I have shuffled a deck of 52 cards.\n")

    try:
        num_to_deal = int(input("How many cards would you like?: "))
    except ValueError:
        print("\nInvalid number. Exiting.")
        input("\nPress any key to continue . . .")
        return

    print("\nHere are your cards:")
    dealt = 0
    for _ in range(num_to_deal):
        card = deck.deal()
        if card is None:
            break
        print(card)
        dealt += 1

    remaining = deck.count()
    print(f"\nThere are {remaining} cards left in the deck.\n")
    print("Good luck!")
    input("Press any key to continue . . .")

if __name__ == "__main__":
    main()


