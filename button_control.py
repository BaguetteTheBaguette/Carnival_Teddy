#import gpiozero
#from gpiozero import AngularServo
#from gpiozero import Button 

#https://gpiozero.readthedocs.io/en/stable/

#def button_pressed():
 #   pass
import pygame 
from gpiozero import Button
global a_button_pressed
a_button_pressed = 5

# blue_button = Button(17)
# yellow_button = Button(27)
# red_button = Button(22)
# green_button = Button(23)
# white_button = Button(24)



yellow_pressed = pygame.USEREVENT + 1 
white_pressed = pygame.USEREVENT + 2 
red_pressed = pygame.USEREVENT + 3 
green_pressed = pygame.USEREVENT + 4 
blue_pressed = pygame.USEREVENT + 5 
any_pressed = pygame.USEREVENT + 6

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
    


def wait_for_any_button():

    global a_button_pressed
    yellow_button.when_pressed = yellow_button_pressed 
    white_button.when_pressed = white_button_pressed 
    red_button.when_pressed = red_button_pressed 
    green_button.when_pressed = green_button_pressed 
    blue_button.when_pressed = blue_button_pressed 
    while a_button_pressed == 5:
        pass
    #print(a_button_pressed)
    return a_button_pressed

# def check_for_any_button():

#     a_button_pressed = 0 if yellow_button.is_pressed else 5
#     a_button_pressed = 1 if white_button.is_pressed else 5
#     a_button_pressed = 2 if red_button.is_pressed else 5
#     a_button_pressed = 3 if green_button.is_pressed else 5
#     a_button_pressed = 4 if blue_button.is_pressed else 5

#     return a_button_pressed
