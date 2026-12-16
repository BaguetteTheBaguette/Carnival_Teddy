#from time import sleep
from gpiozero import LED

blue_led = LED(5)
green_led = LED(6)
yellow_led = LED(26)
red_led = LED(13)
white_led = LED(19)

# def blue_led_control(number):
#     if number == 1:
#         blue_led.on()
#     else:  
#         blue_led.off()
# blue_led(1)

from time import sleep


while True:
  red_led.on()
  yellow_led.on()
  blue_led.on()
  green_led.on()
  white_led.on()