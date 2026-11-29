import cards

def create_player(name):
    return {"name":name,"player cards":[]}

def play_turn(player,deck):
    hand = player["player cards"]
    cards.make_draw(hand,deck)
    last_drew = player["player cards"][-1]
    print(f"You drew: {last_drew}")
    calculate_sum(hand)


def calculate_sum(hand):
    if "A" in hand:
        current_sum = sum(hand[:hand.index("A")]+hand[hand.index("A")+1:])\
            +11*hand.count("A")
        if current_sum>21:
            return current_sum - 10*hand.count("A")
        return current_sum
    return sum(hand)
