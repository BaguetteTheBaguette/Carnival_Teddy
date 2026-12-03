#import gpiozero
#from gpiozero import AngularServo
#from gpiozero import Button 

#https://gpiozero.readthedocs.io/en/stable/

#def button_pressed():
 #   pass

from gpiozero import Button

button = Button(3)
button.wait_for_press()
print("The button was pressed!")