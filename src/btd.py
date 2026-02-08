from dataclasses import dataclass
import random

from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np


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


def play_shotgun(deck: list[Card], board: list[Pile]) -> int:
    while deck and can_game_continue(board):
        card = deck.pop()

        ram_index = random.choice([i for i, p in enumerate(board) if p.playable])

        pile = board[ram_index]
        top_rank = pile.top.rank

        guess_higher = random.choice([True, False])

        correct = (
            card.rank != top_rank
            and (card.rank > top_rank and guess_higher)
            or (card.rank < top_rank and not guess_higher)
        )

        pile.cards.append(card)

        if not correct:
            pile.playable = False

        cards_left = len(deck)

        if cards_left == 0:
            if can_game_continue(board):
                cards_left = -1

    return cards_left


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
            card.rank != top_rank
            and (card.rank > top_rank and guess_higher)
            or (card.rank < top_rank and not guess_higher)
        )

        pile.cards.append(card)

        if not correct:
            pile.playable = False

        cards_left = len(deck)

        if cards_left == 0:
            if can_game_continue(board):
                cards_left = -1

    return cards_left


def play_basic_cc(deck: list[Card], board: list[Pile]) -> int:
    card_count = 0
    for pile in board:
        if pile.top.rank > TARGET_RANK:
            card_count += 1

        elif pile.top.rank < TARGET_RANK:
            card_count -= 1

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
            if card_count < 0:
                guess_higher = True
            elif card_count > 0:
                guess_higher = False
            else:
                guess_higher = random.choice([True, False])
        elif best_distance < 0:
            guess_higher = True
        else:
            guess_higher = False

        correct = (
            card.rank != top_rank
            and (card.rank > top_rank and guess_higher)
            or (card.rank < top_rank and not guess_higher)
        )

        pile.cards.append(card)

        if card.rank > TARGET_RANK:
            card_count += 1

        elif card.rank < TARGET_RANK:
            card_count -= 1

        if not correct:
            pile.playable = False

        cards_left = len(deck)

        if cards_left == 0:
            if can_game_continue(board):
                cards_left = -1

    return cards_left


def sim(game_algo: callable) -> int:
    deck = build_deck()
    random.shuffle(deck)

    board = [Pile(cards=[deck.pop()]) for _ in range(NUM_PILES)]

    return game_algo(deck, board)


def plot_histogram(cards_left: list[int]):
    plt.hist(cards_left, bins=34)
    plt.gca().yaxis.set_major_formatter(PercentFormatter(xmax=len(cards_left)))
    plt.xlabel("Cards left in deck")
    plt.ylabel("Percentage of simulations")
    plt.title("Distribution of cards left")
    plt.show()


def plot_regression_to_mean(cards_left: list[int]):
    wins_losses = np.array([1 if x == -1 else 0 for x in cards_left])

    running_mean = np.cumsum(wins_losses) / np.arange(1, len(wins_losses) + 1)

    expected_value = wins_losses.mean()

    plt.figure(figsize=(10, 5))
    plt.plot(running_mean, label="Running win rate")
    plt.axhline(expected_value, color="red", linestyle="--", label="Expected win rate")

    plt.xscale("log")

    plt.xlabel("Number of simulations")
    plt.ylabel("Win probability")
    plt.title("Regression to the Mean in Monte Carlo Simulation")
    plt.legend()
    plt.show()
