## How to Play the Game

### Goal
Clear all nine piles by correctly guessing whether the next card will be higher or lower than the top card of a chosen pile.

### Setup
- Shuffle a standard 52-card deck.
- Deal nine piles face down, usually arranged as:
  - 3 rows of 3 cards (grid style).
- Turn the top card of each pile face up.
- Place the remaining deck face down — this is your draw pile.
- Before starting, decide:
  - Do ties count as a loss?
  - Will the Ace be high or low?

### Card Values
- 2–10 = Face value  
- Jack = 11  
- Queen = 12  
- King = 13  
- Ace = Decide before playing (1 or 14)

### How to Play
- Choose any one of the nine face-up piles.
- Guess whether the next card from the draw pile will be:
  - Higher, or  
  - Lower than that pile’s top card.
- Turn over the top card from the draw pile:
  - If correct → place the drawn card face up on that pile.
  - If incorrect → the pile is “dead” (it cannot be used again).
- Continue playing using any active pile.
- When a pile runs out of face-down cards, it is cleared.
- Keep going until:
  - All nine piles are cleared, or  
  - All piles are dead.

## Simulations
To calculate the probability of winning, three Monte Carlo simulations were run:
- **“Shotgun”** – Completely random play.
- **“Play_7”** – Always play the pile whose top card has the greatest distance from the middle value (7), maximising the chance of a correct higher/lower guess.
- **"Basic_CC"** – If there is no distance advantage, use previously revealed cards to estimate whether higher or lower is more likely.
---
[View the simulation notebook](./notebook.ipynb)
