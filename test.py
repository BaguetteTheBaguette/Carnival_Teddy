#from rock_paper_scissors_lizard_spock import play_rpsls
import pygame
from teddy_arm_control import cheer
import sys
import time
from time import sleep
import random
from gpiozero import Button
from gpiozero import LED
state = 0
global a_button_pressed
a_button_pressed = 5

blue_button = Button(17,bounce_time=0.2)
yellow_button = Button(27,bounce_time=0.2)
red_button = Button(22,bounce_time=0.2)
green_button = Button(23,bounce_time=0.2)
white_button = Button(24,bounce_time=0.2)
blue_led = LED(5)
green_led = LED(6)
# yellow_led = LED(26)
# red_led = LED(13)
# white_led = LED(19)
pygame.init()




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
 
yellow_button.when_pressed = yellow_button_pressed 
white_button.when_pressed = white_button_pressed 
red_button.when_pressed = red_button_pressed 
green_button.when_pressed = green_button_pressed 
blue_button.when_pressed = blue_button_pressed    



while True:   
    for event in pygame.event.get():
 
        if event.type == yellow_pressed:
            print("yellow pressed")
        if event.type == blue_pressed:
            print("blue pressed")
        if event.type == red_pressed:
            print("red pressed")
        if event.type == green_pressed:
            print("green pressed")
        if event.type == white_pressed:
            print("white pressed")