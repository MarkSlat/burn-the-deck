from dataclasses import dataclass
import random

from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter


NUM_PILES = 9
TARGET_RANK = 7


@dataclass
class Card:
    suit: str
    rank: int


@dataclass
class Pile:
    cards: list[Card]
    playable: bool = True

    @property
    def top(self) -> Card:
        return self.cards[-1]


def build_deck() -> list[Card]:
    return [
        Card(suit, rank)
        for suit in ("Hearts", "Diamonds", "Clubs", "Spades")
        for rank in range(1, 14)
    ]


def can_game_continue(board: list[Pile]) -> bool:
    return any(pile.playable for pile in board)


def play_7(deck: list[Card], board: list[Pile]) -> int:
    while deck and can_game_continue(board):
        card = deck.pop()

        # choose pile furthest from 7
        best_index = None
        best_distance = 0

        for i, pile in enumerate(board):
            if not pile.playable:
                continue

            distance = pile.top.rank - TARGET_RANK

            if best_index is None or abs(distance) > abs(best_distance):
                best_index = i
                best_distance = distance

        pile = board[best_index]
        top_rank = pile.top.rank

        # guessing logic
        if best_distance == 0:
            guess_higher = random.choice([True, False])
        elif best_distance < 0:
            guess_higher = True
        else:
            guess_higher = False

        correct = (
            card.rank != top_rank and
            (card.rank > top_rank and guess_higher) or
            (card.rank < top_rank and not guess_higher)
        )

        pile.cards.append(card)

        if not correct:
            pile.playable = False
            
        cards_left = len(deck)
            
        if cards_left == 0:
            if can_game_continue(board):
                cards_left = -1

    return cards_left


def sim() -> int:
    deck = build_deck()
    random.shuffle(deck)

    board = [Pile(cards=[deck.pop()]) for _ in range(NUM_PILES)]

    return play_7(deck, board)

cards_left = [sim() for _ in range(1000000)]

plt.hist(cards_left, bins=34)
plt.gca().yaxis.set_major_formatter(PercentFormatter(xmax=len(cards_left)))
plt.show()