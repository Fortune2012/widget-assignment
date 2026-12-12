from tkinter import *
from datetime import date

root = Tk()
root.title= 'Welcome user!!!!!'
root.geometry = '500x400'
root.config(bg="white")
root.mainloop()

lbl = Label(text = 'YOOOOOOO!!!', fg='blue', bg=' red', height = 5, width=500, font=('times new roman', 25, 'bold'))
name_lbl = Label(text = 'full name:', fg='red', bg='light blue', height = 2, width=500, font=('times new roman', 18, 'bold'))
name_entry = Entry( font=('times new roman', 15, 'bold'), width = 30, justify=CENTER)

def welcome_message():
    name_entry.get()
    print(f"Welcome, {name_entry.get()}!")
    print(f'the date iz {date}')


def display():
    name = name_entry.get()
    global Message
    message = 'welcome to the application! \n todays date is: '
    greet = f"hello {name}\n"


    text_box.insert(END, greet )
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(height = 3)
btn = Button(text='Begin', command=display, height=1, bg='light blue', fg ='white')
#organize all the widgets in the window
lbl.pack(pady=10)
name_lbl.pack(pady=20)
name_entry.pack(pady=20)
btn.pack(pady=10)
text_box.pack(pady=10)

root.mainloop()