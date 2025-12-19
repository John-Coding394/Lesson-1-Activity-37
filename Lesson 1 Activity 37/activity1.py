from tkinter import *

window = Tk()
window.title('Tkinter Sample Window')
window.geometry('300x300')

def on_button_click():
    entered_text = entry.get()
    greeting.config(text=f"hello {entered_text}")

greeting = Label(text="Hello user", fg='black', bg='white')
greeting.pack()

button = Button(text="Click me", bg='black', fg='white', command=on_button_click)
button.pack()

entry = Entry(fg='yellow', bg='blue', width=50)
entry.pack()

frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()

label = Label(master=frame, text='sample frame')
label.pack()

textbook = Text(fg='green', bg='yellow')
textbook.pack()

window.mainloop()