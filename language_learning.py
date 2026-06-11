import tkinter as tk

words = [
    ("Hello", "नमस्कार"),
    ("Thank You", "धन्यवाद"),
    ("Good Morning", "शुभ प्रभात"),
    ("Friend", "मित्र"),
    ("Book", "पुस्तक")
]

current = 0

def show_translation():
    translation_label.config(text=words[current][1])

def next_word():
    global current
    current = (current + 1) % len(words)
    word_label.config(text=words[current][0])
    translation_label.config(text="")

def previous_word():
    global current
    current = (current - 1) % len(words)
    word_label.config(text=words[current][0])
    translation_label.config(text="")

root = tk.Tk()
root.title("Language Learning App")
root.geometry("500x300")

title = tk.Label(root, text="Language Learning App",
                 font=("Arial", 18, "bold"))
title.pack(pady=10)

word_label = tk.Label(root,
                      text=words[current][0],
                      font=("Arial", 24))
word_label.pack(pady=20)

translation_label = tk.Label(root,
                             text="",
                             font=("Arial", 18),
                             fg="blue")
translation_label.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

tk.Button(btn_frame,
          text="Previous",
          command=previous_word).grid(row=0, column=0, padx=5)

tk.Button(btn_frame,
          text="Show Translation",
          command=show_translation).grid(row=0, column=1, padx=5)

tk.Button(btn_frame,
          text="Next",
          command=next_word).grid(row=0, column=2, padx=5)

root.mainloop()