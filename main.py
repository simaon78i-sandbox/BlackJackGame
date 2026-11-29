import cards
import game

def play_player(player,deck):
    
    user_choice = ""
    print("=== Blackjack ===")
    while user_choice!="s" and game.calculate_sum(player["player cards"])<=21:
        user_choice = input(f"""
Your hand: {" ".join(str(val) for val in player["player cards"])} | Total: {game.calculate_sum(player["player cards"])}
Draw or stand? [d/s]:""")
        if user_choice=="d":
            game.play_turn(player,deck)
        elif user_choice!= "s":
            print("Invalid format!!")
    
    
def play_computer(player,deck):
    print("Computer's turn")
    while game.calculate_sum(player["player cards"])<18:
        game.play_turn(player,deck)
        print(f"""Computer's hand: {" ".join(str(val) for val in player["player cards"])} | Total: {game.calculate_sum(player["player cards"])}
Computer draws: {player["player cards"][-1]}""")


def play_game():
    deck = cards.create_deck()
    player_game = game.create_player("Player")
    computer = game.create_player("Computer")
    cards.give_cards_to_players(player_game["player cards"],\
        computer["player cards"],deck)
    play_player(player_game,deck)
    play_computer(computer,deck)
    player_score  = game.calculate_sum(player_game["player cards"])
    computer_score = game.calculate_sum(computer["player cards"])
    print(f"Final score: You {player_score} | Computer {computer_score}")
    if (computer_score>player_score and computer_score<=21) or player_score>21:
        print("You lose!")
    elif computer_score>21 or (player_score>computer_score and player_score<=21):
        print("You win!")
    else:
        print("Draw")


if __name__=="__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print("\nGoodbye :)")