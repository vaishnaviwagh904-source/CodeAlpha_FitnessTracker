import tkinter as tk
import random

quotes = [
    ("The future depends on what you do today.", "Mahatma Gandhi"),
    ("Stay hungry, stay foolish.", "Steve Jobs"),
    ("Success is not final; failure is not fatal.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Dream big and dare to fail.", "Norman Vaughan")
]

def new_quote():
    quote, author = random.choice(quotes)
    quote_label.config(text=f'"{quote}"')
    author_label.config(text=f"- {author}")

root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("600x300")

title = tk.Label(root, text="Random Quote Generator", font=("Arial", 18, "bold"))
title.pack(pady=10)

quote_label = tk.Label(root, text="", wraplength=500, font=("Arial", 14))
quote_label.pack(pady=20)

author_label = tk.Label(root, text="", font=("Arial", 12, "italic"))
author_label.pack(pady=5)

btn = tk.Button(root, text="New Quote", command=new_quote, font=("Arial", 12))
btn.pack(pady=20)

# Show a quote when app starts
new_quote()

root.mainloop()