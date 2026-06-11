import tkinter as tk
from tkinter import messagebox

records = []

def add_record():
    activity = activity_entry.get()
    calories = calories_entry.get()

    if activity and calories:
        record = f"{activity} - {calories} Calories"
        records.append(record)

        listbox.insert(tk.END, record)

        activity_entry.delete(0, tk.END)
        calories_entry.delete(0, tk.END)

        total_label.config(text=f"Total Activities: {len(records)}")
    else:
        messagebox.showwarning("Input Error", "Please fill all fields")

root = tk.Tk()
root.title("Fitness Tracker App")
root.geometry("500x400")

title = tk.Label(root, text="Fitness Tracker", font=("Arial", 18, "bold"))
title.pack(pady=10)

tk.Label(root, text="Activity").pack()
activity_entry = tk.Entry(root, width=30)
activity_entry.pack(pady=5)

tk.Label(root, text="Calories Burned").pack()
calories_entry = tk.Entry(root, width=30)
calories_entry.pack(pady=5)

tk.Button(root, text="Add Activity", command=add_record).pack(pady=10)

listbox = tk.Listbox(root, width=50, height=10)
listbox.pack(pady=10)

total_label = tk.Label(root, text="Total Activities: 0", font=("Arial", 12))
total_label.pack()

root.mainloop()