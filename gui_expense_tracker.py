import tkinter as tk
from tkinter import messagebox
import json

# load data
try:
    with open("expenses.json", "r") as file:
        data = json.load(file)
except:
    data = []

# functions
def add_income():
    try:
        amount = float(entry.get())
        data.append({"type": "income", "amount": amount})
        save_data()
        messagebox.showinfo("Success", "Income added")
        entry.delete(0, tk.END)
    except:
        messagebox.showerror("Error", "Enter valid amount")

def add_expense():
    try:
        amount = float(entry.get())
        data.append({"type": "expense", "amount": amount})
        save_data()
        messagebox.showinfo("Success", "Expense added")
        entry.delete(0, tk.END)
    except:
        messagebox.showerror("Error", "Enter valid amount")

def show_balance():
    balance = 0
    for item in data:
        if item["type"] == "income":
            balance += item["amount"]
        else:
            balance -= item["amount"]
    messagebox.showinfo("Balance", f"Current Balance: {balance}")

def save_data():
    with open("expenses.json", "w") as file:
        json.dump(data, file)

# window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("300x200")

# UI
tk.Label(root, text="Enter Amount").pack(pady=5)
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Add Income", command=add_income).pack(pady=5)
tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="Show Balance", command=show_balance).pack(pady=5)

root.mainloop()