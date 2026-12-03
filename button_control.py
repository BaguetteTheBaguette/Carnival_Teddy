#import gpiozero
#from gpiozero import AngularServo
#from gpiozero import Button 

#https://gpiozero.readthedocs.io/en/stable/

#def button_pressed():
 #   pass

from gpiozero import Button


blue_button = Button(17)
blue_button.wait_for_press()
print("The blue button was pressed!")
