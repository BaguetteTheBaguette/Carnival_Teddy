import tkinter as tk
from tkinter import *
from tkinter import ttk
import pygame

#from PIL import Image
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

photos = ["pictures/rpsls_button.PNG", "pictures/tic_tac_toe_button.PNG", "pictures/simon_button.PNG", "pictures/fourth_game.PNG", "pictures/rock_button.PNG", "pictures/paper_button.PNG"]

rpsls_button = pygame.image.load(photos[0]).convert_alpha()
rpsls_button_rect = rpsls_button.get_rect()
red__button_image = pygame.image.load(photos[1]).convert_alpha()
red__button_rect = red__button_image.get_rect()
green_button_image = pygame.image.load(photos[2]).convert_alpha()
green_button_rect = green_button_image.get_rect()
blue__button_image = pygame.image.load(photos[3]).convert_alpha()
blue__button_rect = blue__button_image.get_rect()
# def page(page_number):
#     window = tk.Tk()
#     # window.attributes('-fullscreen',True)
#     if page_number == 0:
#         rpsls = tk.PhotoImage(file=photos[0])
#         rpsls = rpsls.subsample(1, 1)
#         rpsls_label = tk.Label(window, image=rpsls)
#         rpsls_label.place(relx=0.25, rely=0.25, anchor="center")
#     if page_number == 1:
#         tic = tk.PhotoImage(file=photos[1])
#         tic = tic.subsample(1, 1)
#         tic_label = tk.Label(window, image=tic)
#         tic_label.place(relx=0.75, rely=0.25, anchor="center")

#     window.mainloop()

# screen_width=700
# screen_height=400
# screen=pygame.display.set_mode([screen_width, screen_height])

(width, height) = screen.get_size()
quarter_one = (width/4, height/4)
quarter_two = (.75 * width, height/4)
quarter_three = (width/4, .75 * height)
quarter_four = (.75* width, .75 * height)

# page = 0


# while page == 0:
def home_page():
    screen.fill((255, 254, 195))
    rpsls_button_rect.center = quarter_one
    screen.blit(rpsls_button, rpsls_button_rect)
    red__button_rect.center = quarter_two
    screen.blit(red__button_image, red__button_rect)
    green_button_rect.center = quarter_three
    screen.blit(green_button_image, green_button_rect)
    blue__button_rect.center = quarter_four
    screen.blit(blue__button_image, blue__button_rect)
    pygame.display.flip()

home_page()

while True:
    pass



















#frm = ttk.Frame(root, padding=100)
# frm.grid()
# ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
# ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)

#import gpiozero
#from gpiozero import Button

#img = Image.open("Nanci_test.webp")
#img.show()