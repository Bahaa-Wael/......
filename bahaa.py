# ================================================================
# Project: Mini Web Browser Launcher
# Student Name: Bahaa Wael
# ================================================================
from tkinter import *
import webbrowser

def open_link():
    link = entry.get().strip()
    if "." not in link:  
        link = link + ".com" 
    if not link.startswith("http://") and not link.startswith("https://"):
        link = "https://" + link
    try:
        webbrowser.open(link)
        status_label.config(text="تم فتح الرابط ✔️", fg="green")
    except:
        status_label.config(text="❌ في مشكلة في الرابط", fg="red")

root = Tk()
root.title("Mini Web Browser")
root.geometry("500x300")
root.resizable(False, False)

title_label = Label(root, text="Mini Web Browser", font="Helvetica 18 bold")
title_label.pack(pady=20)

entry = Entry(root, width=45, font="Helvetica 12")
entry.pack(pady=10)

open_button = Button(
    root,
    text="Open Link",
    fg="white",
    bg="blue",
    font="Helvetica 12 bold",
    padx=20,
    pady=5,
    command=open_link,
)
open_button.pack(pady=10)

status_label = Label(root, text="", font="Helvetica 10")
status_label.pack(pady=15)

exit_button = Button(
    root,
    text="Exit",
    fg="white",
    bg="red",
    font="Helvetica 12 bold",
    padx=20,
    pady=5,
    command=root.quit,
)
exit_button.pack()

root.mainloop()




