from rock_paper_scissors_lizard_spock import play_rpsls
import pygame
from teddy_arm_control import cheer
from button_control import wait_for_any_button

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
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

from screen_control import home_page # keep this here



next_game = 5
def teddy():
    home_page(screen)
    next_game = wait_for_any_button()
    if next_game == 0:
        play_rpsls()
    else:
        print("not rpsls")

if __name__ == "__main__":
    while True:
        teddy()

pygame.quit()
sys.exit()




