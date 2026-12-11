
import random
from teddy_arm_control import cheer
from button_control import wait_for_any_button 

options = ("Rock", "Paper", "Scissors", "Lizard", "Spock")
tie_ = "You & Teddy Tie" # _ added so variables have same characters
lose = "Teddy Wins"
win_ = "You Win!"
results = (
(tie_, lose, win_, win_, lose, "Rock"),
(win_, tie_, lose, lose, win_, "Paper"),
(lose, win_, tie_, win_, lose, "Scissors"),
(lose, win_, lose, tie_, win_, "Lizard"),
(win_, lose, win_, lose, tie_, "Spock")
)


def play_rpsls():
    teddy_move = random.randint(0,4) # picks random number for teddy's move
    player_move_index = wait_for_any_button() # finds the integer corresponding to the key the player clicked
    result = results[player_move_index][teddy_move] # finds result of game based on player and teddy move
    print("Teddy Played " + options[teddy_move] + " & You Played " + options[player_move_index] + " So " + result ) # prints result
    if result == lose: # checks if player lost
        cheer() # calls cheer to move arms




# def teddy():
#     page(0)
#     player_select = ""
#     print("running")
#     player_select = input("press: r, y, g, b\n") # represents button color for now
#     if player_select == "r":
#         page(1)
#         play_rpsls()
#         teddy()
#     # if player_select == "y":
#     #     print("y") #will eventually be code to play tictactoe
#     # if player_select == "g":
#     #     print("g") #pass #will eventually be code to play simon says
#     # if player_select == "b":
#     #     print("b") #pass #will eventually be code to play fourth game
        
        
# teddy()

#cheer()       
#wait_for_any_button()
# pygame.init()
# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

#from screen_control import home_page # keep this here

# def teddy():
#     next_game = 5
#     timeout_counter = 0
#     while next_game == 5 and timeout_counter < 25:
#         home_page(screen)
#         next_game = check_for_any_button()
#         if next_game == 0:
#             play_rpsls()
#         timeout_counter += 1
#         sleep(0.01)

# if __name__ == "__main__":
#     button = wait_for_any_button()
#     teddy()
#     pygame.quit()
#     sys.exit()

#play_rpsls()




