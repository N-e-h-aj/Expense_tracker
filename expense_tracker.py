import tkinter as tk
from tkinter import ttk
import csv
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Initialize main window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("600x500")

# Categories
categories = ["Food", "Transport", "Entertainment", "Other"]

# Widgets
tk.Label(root, text="Amount").grid(row=0, column=0)
amount_entry = tk.Entry(root)
amount_entry.grid(row=0, column=1)

tk.Label(root, text="Category").grid(row=1, column=0)
category_var = tk.StringVar()
category_menu = ttk.Combobox(root, textvariable=category_var, values=categories)
category_menu.grid(row=1, column=1)

tk.Label(root, text="Date (YYYY-MM-DD)").grid(row=2, column=0)
date_entry = tk.Entry(root)
date_entry.grid(row=2, column=1)

expense_listbox = tk.Listbox(root, width=50)
expense_listbox.grid(row=4, column=0, columnspan=2)

# Functions
def add_expense():
    amount = amount_entry.get()
    category = category_var.get()
    date = date_entry.get()
    
    # Save to CSV
    with open("expenses.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount])
    
    # Update Listbox
    expense_listbox.insert(tk.END, f"{date} | {category} | ${amount}")

def show_chart():
    # Read CSV and aggregate data
    data = {}
    with open("expenses.csv") as f:
        reader = csv.reader(f)
        for row in reader:
            cat = row[1]
            amt = float(row[2])
            data[cat] = data.get(cat, 0) + amt
    
    # Plot pie chart
    fig, ax = plt.subplots()
    ax.pie(data.values(), labels=data.keys(), autopct='%1.1f%%')
    ax.set_title("Monthly Expenses")
    
    # Embed in Tkinter
    chart_window = tk.Toplevel(root)
    canvas = FigureCanvasTkAgg(fig, master=chart_window)
    canvas.draw()
    canvas.get_tk_widget().pack()

# Buttons
tk.Button(root, text="Add Expense", command=add_expense).grid(row=3, column=0)
tk.Button(root, text="Show Monthly Chart", command=show_chart).grid(row=3, column=1)

root.mainloop()
