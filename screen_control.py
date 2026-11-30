import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image



window = tk.Tk()
window.attributes('-fullscreen',True)


Nanci = tk.PhotoImage(file="Nanci.png")
Nanci = Nanci.subsample(2, 2)

Nanci_label = tk.Label(window, image=Nanci)
Nanci_label.place(relx=0.5, rely=0.5, anchor="center")

window.mainloop()


# window = tk.Tk()
# window.title("Hello")

#class PhotoImage(name=None, cnf={}, master=None):

   # image_one = PhotoImage(Nanci_test.webp)



















#frm = ttk.Frame(root, padding=100)
# frm.grid()
# ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
# ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)

#import gpiozero
#from gpiozero import Button

#img = Image.open("Nanci_test.webp")
#img.show()