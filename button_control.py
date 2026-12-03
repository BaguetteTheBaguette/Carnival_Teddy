#import gpiozero
#from gpiozero import AngularServo
#from gpiozero import Button 

#https://gpiozero.readthedocs.io/en/stable/

#def button_pressed():
 #   pass

from gpiozero import Button

button = Button(17)
button.wait_for_press()
print("The button was pressed!")