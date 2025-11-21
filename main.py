import random
CARDS_NUMBER = 52 #1 deck
SEEDS= ["hearts", "diamonds", "clubs", "spades"]
CARD_SCALE = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,"Jack","Queen","King","Ace"]
PLAYER_STAYS_AT=14
class Card:
    _id_counter = 0
    def __init__(self, seed, number):
        self.id = Card._id_counter
        self.seed = seed
        self.number = number
        Card._id_counter += 1

    def __str__(self):
        return f"{self.number} of {self.seed}"

class Deck:
    def __init__(self, cards):
        self.cards = cards

    def __str__(self):
        return "\n".join(str(card) for card in self.cards)

def shuffle_deck(deck: Deck):
    for i in range(len(deck.cards)-1, 0, -1):
        j = random.randint(0, i)
        deck.cards[i], deck.cards[j] = deck.cards[j], deck.cards[i]
    return deck

def generate_cards():
    for scale in (CARD_SCALE):
        for seed in SEEDS:
            yield Card(seed, scale)

def simulate_blackjack_game(deck: Deck):
    player_hand=[]
    dealer_hand=[]
    for i in range(2):
        player_hand.append(deck.cards.pop())
        dealer_hand.append(deck.cards.pop())

class Player:
    def __init__(self, hand):
        self.hand = hand
        self.wins = 0
    def add_card(self, card):
        self.hand.append(card)
    def get_hand(self):
        return self.hand
    def win(self):
        self.wins += 1
    def sum_hand(self):
        return sum_cards_value(self.hand)
    
class Dealer(Player):
    def __init__(self, hand):
        super().__init__(hand)
    
def simulate_blackjack_hand(deck: Deck):
    player=Player([])
    dealer=Dealer([])
    for i in range(2): #initial cards giving
        player.add_card(deck.cards.pop())
        dealer.add_card(deck.cards.pop())
    
    if sum_cards_value(player.hand) == 21:
        print("Player BJ!")
    elif sum_cards_value(dealer.hand) == 21:
        print("Dealer BJ!")    
        
    while sum_cards_value(player.hand) < PLAYER_STAYS_AT:
        player.add_card(deck.cards.pop())
    while sum_cards_value(dealer.hand) < 17:
        dealer.add_card(deck.cards.pop())
        
    
        


    


    
def sum_cards_value(hand):
    sum=0
    for card in hand:
        if card.number == "Jack" or card.number == "Queen" or card.number == "King":
            card.number = 10
        elif card.number == "Ace":
            card.number = 11
        sum+=card.number
    return sum

def main():
    deck = Deck(list(generate_cards()))
    shuffled_deck = shuffle_deck(deck)
    simulate_blackjack_hand(shuffled_deck)

if __name__ == "__main__":
    main()


        