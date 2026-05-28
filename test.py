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
import requests
window = tk.Tk()
window.title("Valorant Agent Lookup")
window.geometry("500x400")

title = tk.Label(
    window,
    text="Valorant Agent Lookup",
    font=("Arial", 18,)
)
title.pack(pady=30)

done = tk.Label(window, text="Type your desired Agents name",
                font=("Arial", 12)
)
done.pack(pady=20)
entry = tk.Entry(window, font=("Arial", 14))
entry.pack(pady=10)
result = tk.Label(window, text="", font=("Arial", 12))
result.pack(pady=20)
def search():
    name = entry.get().lower()
button = tk.Button(window, text="Search Agent", font=("Arial", 14), command = search)
button.pack(pady=10)
def search():
    name = entry.get().lower()
    link = "https://valorant-api.com/v1/agents"
    response = requests.get(link)
    data = response.json()["data"]
    for agent in data:
        if agent["displayName"].lower() == name:
            role = agent["role"]["displayName"] if agent["role"] else "Idk"
            result.config(text=role)
            return
        result.config(text="Not found")
    
window.mainloop()
