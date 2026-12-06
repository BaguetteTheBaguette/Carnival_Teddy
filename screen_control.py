import tkinter as tk
from tkinter import *
from tkinter import ttk
import pygame

from PIL import Image
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

photos = ["rpsls_button.PNG", "red_button.PNG", "simon_button.PNG" "fourth_button.PNG", "rock_button.PNG", "paper_button.PNG"]

photo_one = pygame.image.load(photos[0]).convert_alpha()
photo_one_rect = photo_one.get_rect()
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
print(quarter_one)



while True:
    screen.fill((255, 254, 195))
    #screen.blit(photo_one, quarter_one)
    photo_one_rect.center = quarter_one
    screen.blit(photo_one, photo_one_rect)
    pygame.display.flip()



















#frm = ttk.Frame(root, padding=100)
# frm.grid()
# ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
# ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)

#import gpiozero
#from gpiozero import Button

#img = Image.open("Nanci_test.webp")
#img.show()