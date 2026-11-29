import cards

def create_player(name):
    return {"name":name,"player cards":[]}

def play_turn(player,deck):
    hand = player["player cards"]
    cards.make_draw(hand,deck)
    last_drew = player["player cards"][-1]
    print(f"You drew: {last_drew if last_drew!= 11 else "A"}")
    if calculate_sum(hand)>21:
        check_for_ace(hand)


def check_for_ace(hand):
    if "A" in hand:
        hand.pop(hand.index("A"))
        hand.append(1)

def calculate_sum(hand):
    if "A" in hand:
        return sum(hand[:hand.index("A")]+hand[hand.index("A")+1:])\
            +11*hand.count("A")
    return sum(hand)
