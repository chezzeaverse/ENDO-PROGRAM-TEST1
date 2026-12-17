import tkinter as tk
from tkinter import PhotoImage



parent = tk.Tk()
parent.title("ENDO STAGE GUI THING IDK THIS IS A TEST")


image = PhotoImage(file="room1.png")



image_label = tk.Label(parent, image=image)
image_label.pack()

parent.mainloop()