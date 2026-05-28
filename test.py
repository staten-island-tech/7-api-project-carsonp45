""" import tkinter as tk
window = tk.Tk()
window.title("Tkinter test")
window.geometry("500x400")
def change_label():
    label.config(text="You clicked the button")
label = tk.Label(window, text="Welcome to Tkinter!",
                font=("Arial, 14"))
label.pack(pady=30)
button = tk.Button(window, text="Click me now", font = ("Arial, 15"), command = change_label)
button.pack(pady=20)
window.mainloop() """

import tkinter as tk
window = tk.Tk()
window.title("Valorant Agent Lookup")
window.geometry("500x400")

title = tk.Label(
    window,
    text="Valorant Agent Lookup",
    font=("Arial", 18,)
)
title.pack(pady=30)
window.mainloop()

done = tk.Label(window, text="Type your desired Agents name",
                font=("Arial", 12)
)
done.pack(pady=20)