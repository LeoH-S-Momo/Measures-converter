#In this project, I had to create a miles to km converter

from tkinter import *

window = Tk()
window.title("Miles to Km converter")
window.minsize(width=250, height=250)
window.config(padx=100, pady=100)

#Entry
user_entry = Entry(width=5, font= ("Arial", 24))
user_entry.insert(END, string="0")
user_entry.grid(row=1, column=1)

#Welcoming entry
label_A = Label(height=5, text="Welcome to the miles to kilometres converter", font= ("Arial", 24))
label_A.grid(row=0, column=0, columnspan = 3)

#Post-entry info
label_A = Label(text=" miles", font= ("Arial", 24))
label_A.grid(row=1, column=2)

#Label left
label_B = Label(text="is equal to", font= ("Arial", 24))
label_B.grid(row=2, column=0)

#Result label
label_C = Label(text="0", font= ("Arial", 24))
label_C.grid(row=2, column=1)

#Label right
label_D = Label(text="Km", font= ("Arial", 24))
label_D.grid(row=2, column=2)

def button_clicked():
    value = user_entry.get()
    value = float(value) * 1.6909
    label_C = Label(text=value, font= ("Arial", 24))
    label_C.grid(row=1, column=1)

#Button to calculate
button = Button(text="Calculate", command = button_clicked, font= ("Arial", 24))
button.grid(row=2, column=1)




window.mainloop()