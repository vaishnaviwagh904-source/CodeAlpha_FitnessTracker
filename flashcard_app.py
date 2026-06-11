import tkinter as tk
from tkinter import simpledialog, messagebox

# Initial flashcards
flashcards = [
    {"question": "What is Python?", "answer": "A Programming Language"},
    {"question": "What is HTML?", "answer": "A Markup Language"},
    {"question": "What is CSS?", "answer": "Used for Styling Web Pages"}
]

current = 0

# Display question
def show_question():
    question_label.config(text=flashcards[current]["question"])
    answer_label.config(text="")

# Show answer
def show_answer():
    answer_label.config(text=flashcards[current]["answer"])

# Next card
def next_card():
    global current
    if current < len(flashcards) - 1:
        current += 1
        show_question()

# Previous card
def prev_card():
    global current
    if current > 0:
        current -= 1
        show_question()

# Add flashcard
def add_card():
    question = simpledialog.askstring("Add Card", "Enter Question:")
    answer = simpledialog.askstring("Add Card", "Enter Answer:")

    if question and answer:
        flashcards.append({"question": question, "answer": answer})
        messagebox.showinfo("Success", "Flashcard Added!")

# Delete flashcard
def delete_card():
    global current

    if len(flashcards) > 1:
        flashcards.pop(current)

        if current >= len(flashcards):
            current = len(flashcards) - 1

        show_question()
        messagebox.showinfo("Success", "Flashcard Deleted!")
    else:
        messagebox.showwarning("Warning", "Cannot delete last card!")

# GUI Window
root = tk.Tk()
root.title("Flashcard Quiz App")
root.geometry("500x300")

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 16, "bold"),
    wraplength=400
)
question_label.pack(pady=20)

answer_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    fg="blue",
    wraplength=400
)
answer_label.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="Previous", command=prev_card).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Show Answer", command=show_answer).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Next", command=next_card).grid(row=0, column=2, padx=5)

tk.Button(root, text="Add Flashcard", command=add_card).pack(pady=5)
tk.Button(root, text="Delete Flashcard", command=delete_card).pack(pady=5)

show_question()

root.mainloop()