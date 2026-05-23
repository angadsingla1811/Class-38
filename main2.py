#Making a greeting response with current date
from tkinter import *
from datetime import date

root = Tk()
root.title('Learning More into Widgets!')
root.geometry('500x450')

#Adding of widgets
lbl1 = Label(text="Hey There!", fg = "#FF3C00", bg = "#00FF00", height = 1, width = 450)
lbl2 = Label(text="Enter full name:", fg = "#FFA500", bg = "#C0FF3E")
Name_enter = Entry()
text_area = Text(height=3)
text_area.config(state="disabled")

def display():
    name = Name_enter.get()
    global message
    message = "Welcome to the best application made in the qorld. \nToday's date is: "
    greet = "Hello "+name+"\n"
    text_area.config(state="normal")
    text_area.insert(END, greet)
    text_area.insert(END, message)
    text_area.insert(END, date.today().strftime("%d-%m-%Y"))
    text_area.config(state="disabled")

button1 = Button(text="Press", height = 1, fg = "#FF7700", bg = "#7FFF00", command = display)


lbl1.pack()
lbl2.pack()
Name_enter.pack()
button1.pack()
text_area.pack()

root.mainloop()