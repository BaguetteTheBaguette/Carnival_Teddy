import tkinter as tk
from tkinter import *
from tkinter import ttk

from PIL import Image
photos = ["rpsls_button.PNG", "red_button.PNG", "simon_button.PNG" "fourth_button.PNG", "rock_button.PNG", "paper_button.PNG"]




def page(page_number):
    window = tk.Tk()
    # window.attributes('-fullscreen',True)
    if page_number == 0:
        rpsls = tk.PhotoImage(file=photos[0])
        rpsls = rpsls.subsample(1, 1)
        rpsls_label = tk.Label(window, image=rpsls)
        rpsls_label.place(relx=0.25, rely=0.25, anchor="center")
    if page_number == 1:
        tic = tk.PhotoImage(file=photos[1])
        tic = tic.subsample(1, 1)
        tic_label = tk.Label(window, image=tic)
        tic_label.place(relx=0.75, rely=0.25, anchor="center")

    window.mainloop()






















#frm = ttk.Frame(root, padding=100)
# frm.grid()
# ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
# ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)

#import gpiozero
#from gpiozero import Button

#img = Image.open("Nanci_test.webp")
#img.show()