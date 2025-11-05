from tkinter import *
from time import strftime

my_window = Tk()
my_window.title("Clock")

time_label = Label(my_window, text="")

def time():
    string =strftime('%H:%M:%S %p')
    lbl.config(text=string)
    lbl.after(1000, time)

lbl = Label(my_window, font=('calibri', 40, 'bold'),background='maroon',foreground='salmon')

lbl.pack(anchor="center")

time()
my_window.mainloop()