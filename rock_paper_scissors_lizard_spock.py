
import random
#from teddy_arm_control import cheer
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
    #if result == lose: # checks if player lost
        #cheer() # calls cheer to move arms





