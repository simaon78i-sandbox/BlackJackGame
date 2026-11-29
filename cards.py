import random

def create_deck():
    list_to_return = [10 for _ in range(16)]+["A" for _ in range(4)]
    for i in range(2,10):
        list_to_return.append(i)
        list_to_return.append(i)
        list_to_return.append(i)
        list_to_return.append(i)
    return shuffle_deck(list_to_return)

def shuffle_deck(deck):
    for i in range(1000):
        src_location = random.randint(0,51)
        while dest_location := random.randint(0,51) == src_location:
            dest_location = random.randint(0,51)
        card_to_switch = deck.pop(src_location)
        deck.insert(dest_location,card_to_switch)
    return deck

def give_cards_to_players(player,computer,deck):
    player.append(deck[0])
    player.append(deck[1])
    computer.append(deck[2])
    computer.append(deck[3])
    for _ in range(4):
        deck.pop(0)

def make_draw(player_cards,deck):
    player_cards.append(deck.pop(0))

    


         
