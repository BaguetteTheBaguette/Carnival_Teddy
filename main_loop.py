#from rock_paper_scissors_lizard_spock import play_rpsls
import pygame
from teddy_arm_control import cheer
from button_control import white_button_pressed, yellow_button_pressed, red_button_pressed, green_button_pressed, blue_button_pressed
#import sys
import time
from time import sleep
import random
from gpiozero import Button
from gpiozero import LED
state = 0
global a_button_pressed
a_button_pressed = 5
button_delay_time = .15
blue_button = Button(17,bounce_time=button_delay_time)
yellow_button = Button(27,bounce_time=button_delay_time)
red_button = Button(22,bounce_time=button_delay_time)
green_button = Button(23,bounce_time=button_delay_time)
white_button = Button(24,bounce_time=button_delay_time)
blue_led = LED(5)
green_led = LED(6)
# yellow_led = LED(26)
# red_led = LED(13)
# white_led = LED(19)
pygame.init()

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


yellow_pressed = pygame.USEREVENT + 1 
white_pressed = pygame.USEREVENT + 2 
red_pressed = pygame.USEREVENT + 3 
green_pressed = pygame.USEREVENT + 4 
blue_pressed = pygame.USEREVENT + 5 
any_pressed = pygame.USEREVENT + 6

yellow_button.when_pressed = yellow_button_pressed 
white_button.when_pressed = white_button_pressed 
red_button.when_pressed = red_button_pressed 
green_button.when_pressed = green_button_pressed 
blue_button.when_pressed = blue_button_pressed 


def yellow_button_pressed():
    global a_button_pressed
    a_button_pressed = 0
    ADD_yellow = pygame.event.Event(yellow_pressed)
    pygame.event.post(ADD_yellow)



def white_button_pressed():
    global a_button_pressed
    a_button_pressed = 1
    ADD_white = pygame.event.Event(white_pressed)
    pygame.event.post(ADD_white)
    


def red_button_pressed():
    global a_button_pressed
    a_button_pressed = 2
    ADD_red = pygame.event.Event(red_pressed)
    pygame.event.post(ADD_red)

def green_button_pressed():
    global a_button_pressed
    a_button_pressed = 3
    ADD_green = pygame.event.Event(green_pressed)
    pygame.event.post(ADD_green)



def blue_button_pressed():
    global a_button_pressed
    a_button_pressed = 4
    ADD_blue = pygame.event.Event(blue_pressed)
    pygame.event.post(ADD_blue)
    


state = 0
pygame.display.init()
#size = [()]
[(width,height)] = pygame.display.get_desktop_sizes()
screen = pygame.display.set_mode((width, height))
#width = size[0]
#height = size[1]
background_color = (255, 252, 91)
quarter_three = (width/4, height/4)
quarter_one = (.75 * width, height/4)
quarter_four = (width/4, .6 * height)
quarter_two = (.8* width, .6 * height)
fifth_one = (5.5/6 * width, .5 * height)
fifth_two = (.6 * width, .6 * height)
fifth_three = (.25 * width, .1 * height)
fifth_four = (.25 * width, .6 * height)
fifth_five = (.6 * width, .1 * height)


photos = ["pictures/rpsls_button.PNG", "pictures/tic_tac_toe_button.PNG", "pictures/simon_button.PNG", "pictures/trivia.PNG" ]
rpsls_photos = ["pictures/rock.PNG","pictures/paper.PNG","pictures/scissors.PNG","pictures/lizard.PNG","pictures/spock.PNG"]
messages_photos = ["pictures/won.png", "pictures/lose.png", "pictures/tied.png", "pictures/you_played.png", "pictures/teddy_played.png"]
#home screen buttons
rpsls_button = pygame.image.load(photos[0]).convert_alpha()
rpsls_button_rect = rpsls_button.get_rect()
red_button_image = pygame.image.load(photos[1]).convert_alpha()
red_button_rect = red_button_image.get_rect()
green_button_image = pygame.image.load(photos[2]).convert_alpha()
green_button_rect = green_button_image.get_rect()
blue_button_image = pygame.image.load(photos[3]).convert_alpha()
blue_button_rect = blue_button_image.get_rect()

#rpsls buttons
rock_button_image = pygame.image.load(rpsls_photos[0]).convert_alpha()
rock_button_rect = rock_button_image.get_rect()
paper_button_image = pygame.image.load(rpsls_photos[1]).convert_alpha()
paper_button_rect = paper_button_image.get_rect()
scissors_button_image = pygame.image.load(rpsls_photos[2]).convert_alpha()
scissors_button_rect = scissors_button_image.get_rect()
lizard_button_image = pygame.image.load(rpsls_photos[3]).convert_alpha()
lizard_button_rect = lizard_button_image.get_rect()
spock_button_image = pygame.image.load(rpsls_photos[4]).convert_alpha()
spock_button_rect = spock_button_image.get_rect()
#rpsls messages
won_image = pygame.image.load(messages_photos[0]).convert_alpha()
won_rect = won_image.get_rect()
lose_image = pygame.image.load(messages_photos[1]).convert_alpha()
lose_rect = lose_image.get_rect()
tied_image = pygame.image.load(messages_photos[2]).convert_alpha()
tied_rect = tied_image.get_rect()
you_played_image = pygame.image.load(messages_photos[3]).convert_alpha()
you_played_rect = you_played_image.get_rect()
teddy_played_image = pygame.image.load(messages_photos[4]).convert_alpha()
teddy_played_rect = teddy_played_image.get_rect()


result_rpsls = []










while True:
    if state == 0:
        screen.fill(background_color)
        rpsls_button_rect.center = quarter_one
        screen.blit(rpsls_button, rpsls_button_rect)
        red_button_rect.center = quarter_two
        screen.blit(red_button_image, red_button_rect)
        green_button_rect.center = quarter_three
        screen.blit(green_button_image, green_button_rect)
        blue_button_rect.center = quarter_four
        screen.blit(blue_button_image, blue_button_rect)

        pygame.display.flip()
    
    
    for event in pygame.event.get():
       

        
        if event.type == yellow_pressed:
            if state == 0:
                result_rpsls = []
                teddy_move = random.randint(0,4) # picks random number for teddy's move

                screen.fill(background_color)
                rock_button_rect.center = fifth_five
                screen.blit(rock_button_image, rock_button_rect)
                paper_button_rect.center = fifth_one
                screen.blit(paper_button_image, paper_button_rect)
                scissors_button_rect.center = fifth_two
                screen.blit(scissors_button_image, scissors_button_rect)
                lizard_button_rect.center = fifth_three
                screen.blit(lizard_button_image, lizard_button_rect)
                spock_button_rect.center = fifth_four
                screen.blit(spock_button_image, spock_button_rect)
                pygame.display.flip()
                pygame.event.clear()
                time.sleep(1)
                state = 1

                continue
            if state == 1:
                player_move_index = 0
                result = results[player_move_index][teddy_move] # finds result of game based on player and teddy move
                #print("Teddy Played " + options[teddy_move] + " & You Played " + options[player_move_index] + " So " + result ) # prints result
                if result == lose: # checks if player lost
                      # calls cheer to move arms
                    result_rpsls = [player_move_index, teddy_move]
                    screen.fill(background_color)

                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)
                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)
                    lose_rect.center = fifth_one
                    screen.blit(lose_image, lose_rect)
                    pygame.display.flip()

                    cheer()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 2
                    time.sleep(3)
                    state = 0
                    continue
                else:
                    result_rpsls = [player_move_index, teddy_move]
                    screen.fill(background_color)
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)

                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)

                    if result == tie_:
                        tied_rect.center = fifth_one
                        screen.blit(tied_image, tied_rect)
                    else:
                        won_rect.center = fifth_one
                        screen.blit(won_image, won_rect)
                    pygame.display.flip()
                    pygame.event.clear()
                    time.sleep(1)
                    
                    state = 3
                    time.sleep(3)
                    state = 0    

                    continue


        if event.type == white_pressed:
            if state == 1:
                player_move_index = 1
                result = results[player_move_index][teddy_move] # finds result of game based on player and teddy move
                    #print("Teddy Played " + options[teddy_move] + " & You Played " + options[player_move_index] + " So " + result ) # prints result
                if result == lose: # checks if player lost
                    # calls cheer to move arms
                    result_rpsls = [player_move_index, teddy_move]
                    screen.fill(background_color)
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)
                    pygame.display.flip()
                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)
                    lose_rect.center = fifth_one
                    screen.blit(lose_image, lose_rect)
                    cheer()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 2
                    time.sleep(3)
                    state = 0

                    continue
                else:
                    screen.fill(background_color)
                    result_rpsls = [player_move_index, teddy_move]
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)

                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)

                    if result == tie_:
                        tied_rect.center = fifth_one
                        screen.blit(tied_image, tied_rect)
                    else:
                        won_rect.center = fifth_one
                        screen.blit(won_image, won_rect)
                    pygame.display.flip()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 3
                    time.sleep(3)
                    state = 0    

                    continue




        if event.type == red_pressed:
            if state == 1:
                player_move_index = 2
                result = results[player_move_index][teddy_move] # finds result of game based on player and teddy move
                    #print("Teddy Played " + options[teddy_move] + " & You Played " + options[player_move_index] + " So " + result ) # prints result
                if result == lose: # checks if player lost
                        # calls cheer to move arms
                    screen.fill(background_color)
                    result_rpsls = [player_move_index, teddy_move]
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)

                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)

                    pygame.display.flip()
                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)
                    lose_rect.center = fifth_one
                    screen.blit(lose_image, lose_rect)
                    cheer()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 2
                    time.sleep(3)
                    state = 0

                    continue
                else:
                    screen.fill(background_color)
                    result_rpsls = [player_move_index, teddy_move]
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)

                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)

                    if result == tie_:
                        tied_rect.center = fifth_one
                        screen.blit(tied_image, tied_rect)
                    else:
                        won_rect.center = fifth_one
                        screen.blit(won_image, won_rect)
                    pygame.display.flip()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 3
                    time.sleep(3)
                    state = 0    

                    continue





                
        if event.type == green_pressed:
            if state == 1:
                player_move_index = 3
                result = results[player_move_index][teddy_move] # finds result of game based on player and teddy move
                    #print("Teddy Played " + options[teddy_move] + " & You Played " + options[player_move_index] + " So " + result ) # prints result
                if result == lose: # checks if player lost
                    # calls cheer to move arms
                    screen.fill(background_color)
                    result_rpsls = [player_move_index, teddy_move]
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)
                    pygame.display.flip()
                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)
                    lose_rect.center = fifth_one
                    screen.blit(lose_image, lose_rect)
                    cheer()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 2
                    time.sleep(3)
                    state = 0

                    continue
                else:
                    screen.fill(background_color)
                    result_rpsls = [player_move_index, teddy_move]
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)

                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)

                    if result == tie_:
                        tied_rect.center = fifth_one
                        screen.blit(tied_image, tied_rect)
                    else:
                        won_rect.center = fifth_one
                        screen.blit(won_image, won_rect)
                    pygame.display.flip()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 3
                    time.sleep(3)
                    state = 0    

                    continue
            if state == 0: 
                pass

        if event.type == blue_pressed:
            if state == 1:
                player_move_index = 4
                result = results[player_move_index][teddy_move] # finds result of game based on player and teddy move
                    #print("Teddy Played " + options[teddy_move] + " & You Played " + options[player_move_index] + " So " + result ) # prints result
                if result == lose: 
                    screen.fill(background_color)# checks if player lost
                    result_rpsls = [player_move_index, teddy_move]
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = fifth_four
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = fifth_three
                    screen.blit(player_move_image, player_move_rect)
                    pygame.display.flip()
                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)
                    lose_rect.center = fifth_one
                    screen.blit(lose_image, lose_rect)
                    cheer()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 2
                    time.sleep(3)
                    state = 0

                    continue
                else:
                    screen.fill(background_color)
                    result_rpsls = [player_move_index, teddy_move]
                    teddy_move_image = pygame.image.load(rpsls_photos[teddy_move]).convert_alpha()
                    teddy_move_rect = teddy_move_image.get_rect()
                    teddy_move_rect.center = quarter_three
                    screen.blit(teddy_move_image, teddy_move_rect)
                    player_move_image = pygame.image.load(rpsls_photos[player_move_index]).convert_alpha()
                    player_move_rect = player_move_image.get_rect()
                    player_move_rect.center = quarter_four
                    screen.blit(player_move_image, player_move_rect)

                    player_move_rect.center = quarter_two
                    screen.blit(you_played_image, you_played_rect)
                    teddy_played_rect.center = quarter_one
                    screen.blit(teddy_played_image, teddy_played_rect)

                    if result == tie_:
                        tied_rect.center = fifth_one
                        screen.blit(tied_image, tied_rect)
                    else:
                        won_rect.center = fifth_one
                        screen.blit(won_image, won_rect)
                    pygame.display.flip()
                    pygame.event.clear()
                    time.sleep(1)
                    state = 3
                    time.sleep(3)
                    state = 0    

                    continue
    
