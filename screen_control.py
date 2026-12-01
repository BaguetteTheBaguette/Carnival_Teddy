import tkinter as tk
from tkinter import *
from tkinter import ttk

from PIL import Image
photos = ["rpsls_button.PNG", "rock_button.PNG", "paper_button.PNG"]


window = tk.Tk()
window.attributes('-fullscreen',True)


rpsls = tk.PhotoImage(file=photos[0])
rpsls = rpsls.subsample(1, 1)
rpsls = tk.Label(window, image=rpsls)
rpsls.place(relx=0.25, rely=0.25, anchor="center")

window.mainloop()






















#frm = ttk.Frame(root, padding=100)
# frm.grid()
# ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
# ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)

#import gpiozero
#from gpiozero import Button

#img = Image.open("Nanci_test.webp")
#img.show()