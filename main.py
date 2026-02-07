from collections import Counter
from dataclasses import dataclass
import random

from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter


@dataclass
class Card:
    suit: str
    rank: int

def sim():
    deck = []
    for suit in ["Hearts", "Diamonds", "Clubs", "Spades"]:
        for rank in range(1, 14):
            deck.append(Card(suit, rank))

    random.shuffle(deck)

    game_board = [
        ([], True),
        ([], True),
        ([], True),
        ([], True),
        ([], True),
        ([], True),
        ([], True),
        ([], True),
        ([], True),
    ]

    for i in range(0, 9):
        # c =

        game_board[i][0].append(deck.pop())


    def can_game_continue(game_board: list[tuple[list[Card], bool]]):
        if (
            game_board[0][1]
            or game_board[1][1]
            or game_board[2][1]
            or game_board[3][1]
            or game_board[4][1]
            or game_board[5][1]
            or game_board[6][1]
            or game_board[7][1]
            or game_board[8][1]
        ):
            return True
        else:
            return False


    def get_top_card(pile: list[Card]) -> Card:
        return pile[len(pile) - 1]


    def play_7(deck: list[Card], game_board: list[tuple[list[Card], bool]]):

        distance: int
        slot_index: int
        
        deck_count = len(deck)

        while len(deck) > 0:
            card = deck.pop()
            
            deck_count = len(deck)

            distance = 0
            
            slot_index = -1

            if not can_game_continue(game_board):
                break

            for i, slot in enumerate(game_board):
                slot_deck, playable = slot

                if playable:
                    cur_distance = get_top_card(slot_deck).rank - 7
                    
                    if slot_index == -1:
                        distance = cur_distance
                        slot_index = i

                    if abs(cur_distance) > abs(distance):
                        distance = cur_distance
                        slot_index = i

            guess: bool

            if distance == 0:
                guess_int = random.randrange(0, 1)

                if guess_int == 1:
                    guess = True
                else:
                    guess = False

            elif distance < 0:
                guess = True
            elif distance > 0:
                guess = False
                
            selected_slot_card = get_top_card(game_board[slot_index][0])

            if card.rank == selected_slot_card.rank:
                game_board[slot_index][0].append(card)
                game_board[slot_index] = (game_board[slot_index][0], False)
                if deck_count == 0:
                    if can_game_continue(game_board):
                        deck_count = -1

            elif card.rank > selected_slot_card.rank and guess:
                game_board[slot_index][0].append(card)
                if deck_count == 0:
                    deck_count = -1


            elif card.rank < selected_slot_card.rank and not guess:
                game_board[slot_index][0].append(card)
                if deck_count == 0:
                    deck_count = -1

            else:
                game_board[slot_index][0].append(card)
                game_board[slot_index] = (game_board[slot_index][0], False)
                if deck_count == 0:
                    if can_game_continue(game_board):
                        deck_count = -1
                
        return deck_count
    
    return play_7(deck, game_board)

cards_left = []

for i in range(1000000):
    cards_left.append(sim())

# print(len(Counter(cards_left)))

fig = plt.hist(cards_left, bins=34)

plt.gca().yaxis.set_major_formatter(PercentFormatter(xmax=len(cards_left)))

plt.show()