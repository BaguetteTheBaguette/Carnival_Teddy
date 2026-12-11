#import gpiozero
#from gpiozero import AngularServo
#from gpiozero import Button 

#https://gpiozero.readthedocs.io/en/stable/

#def button_pressed():
 #   pass

from gpiozero import Button
global a_button_pressed
a_button_pressed = 5

blue_button = Button(17)
yellow_button = Button(27)
red_button = Button(22)
green_button = Button(23)
white_button = Button(24)








def yellow_button_pressed():
    global a_button_pressed
    a_button_pressed = 0

def white_button_pressed():
    global a_button_pressed
    a_button_pressed = 1

def red_button_pressed():
    global a_button_pressed
    a_button_pressed = 2

def green_button_pressed():
    global a_button_pressed
    a_button_pressed = 3

def blue_button_pressed():
    global a_button_pressed
    a_button_pressed = 4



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
