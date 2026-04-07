import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sapna@123",
    database="expense_tracker"
)

cursor = conn.cursor()

# ---------------- FUNCTIONS ---------------- #

def save_expense():
    try:
        amount = float(amount_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid amount")
        return

    category = category_entry.get().lower()
    date = date_entry.get()

    query = "INSERT INTO expenses (amount, category, date) VALUES (%s, %s, %s)"
    cursor.execute(query, (amount, category, date))
    conn.commit()

    messagebox.showinfo("Success", "Expense Added!")

    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)


def view_expenses():
    expense_list.delete(0, tk.END)

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    for row in rows:
        id, amount, category, date = row
        formatted = f"{id} | {date.strftime('%d-%m-%Y')} | {category} | ₹{amount}"
        expense_list.insert(tk.END, formatted)


def delete_expense():
    selected = expense_list.curselection()

    if not selected:
        messagebox.showerror("Error", "Select an expense to delete")
        return

    selected_text = expense_list.get(selected[0])

    # Extract ID
    exp_id = int(selected_text.split("|")[0].strip())

    query = "DELETE FROM expenses WHERE id = %s"
    cursor.execute(query, (exp_id,))
    conn.commit()

    messagebox.showinfo("Deleted", "Expense removed")
    view_expenses()

def show_chart():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    data = cursor.fetchall()

    if not data:
        messagebox.showerror("Error", "No data to display")
        return

    categories = []
    amounts = []

    for row in data:
        categories.append(row[0])
        amounts.append(row[1])

    import matplotlib.pyplot as plt

    plt.figure(figsize=(6,6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%')
    plt.title("Expense Distribution by Category")

    plt.show()

def on_enter(e):
    e.widget.config(bg="#FF5722")

def on_leave(e):
    e.widget.config(bg="#FF7043")

def show_bar_chart():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    data = cursor.fetchall()

    if not data:
        messagebox.showerror("Error", "No data available")
        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    import matplotlib.pyplot as plt

    plt.figure()
    plt.bar(categories, amounts)
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")

    plt.show()

def filter_by_date():
    date = date_entry.get().strip()

    # ❌ Check empty input
    if not date:
        messagebox.showerror("Error", "Please enter a date")
        return

    # ❌ Optional: basic format check
    if len(date) != 10:
        messagebox.showerror("Error", "Use format YYYY-MM-DD")
        return

    try:
        cursor.execute("SELECT * FROM expenses WHERE date = %s", (date,))
        rows = cursor.fetchall()
    except Exception as e:
        messagebox.showerror("Error", "Invalid date format")
        return

    expense_list.delete(0, tk.END)

    if not rows:
        messagebox.showinfo("Info", "No data found for this date")
        return

    for row in rows:
        id, amount, category, date = row
        formatted = f"{id} | {date.strftime('%d-%m-%Y')} | {category} | ₹{amount}"
        expense_list.insert(tk.END, formatted)

    for row in rows:
        id, amount, category, date = row
        formatted = f"{id} | {date.strftime('%d-%m-%Y')} | {category} | ₹{amount}"
        expense_list.insert(tk.END, formatted)

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Expense Tracker App")
root.geometry("500x500")
root.config(bg="#f5f5f5")

# Title
tk.Label(root, text="💰 Expense Tracker", font=("Arial", 20, "bold"), bg="#f5f5f5").pack(pady=10)

# Frame
frame = tk.Frame(root, bg="#f5f5f5")
frame.pack(pady=10)

# Inputs
tk.Label(frame, text="Amount", bg="#f5f5f5").grid(row=0, column=0, padx=10, pady=5)
amount_entry = tk.Entry(frame)
amount_entry.grid(row=0, column=1)

tk.Label(frame, text="Category", bg="#f5f5f5").grid(row=1, column=0, padx=10, pady=5)
category_entry = tk.Entry(frame)
category_entry.grid(row=1, column=1)

tk.Label(frame, text="Date (YYYY-MM-DD)", bg="#f5f5f5").grid(row=2, column=0, padx=10, pady=5)
date_entry = tk.Entry(frame)
date_entry.grid(row=2, column=1)

# Buttons

btn_add = tk.Button(root, text="Add Expense", command=save_expense, bg="#FF7043", fg="white", width=20)
btn_add.pack(pady=5)
btn_add.bind("<Enter>", on_enter)
btn_add.bind("<Leave>", on_leave)

btn_view = tk.Button(root, text="View Expenses", command=view_expenses, bg="#FF8A65", fg="white", width=20)
btn_view.pack(pady=5)
btn_view.bind("<Enter>", on_enter)
btn_view.bind("<Leave>", on_leave)

btn_delete = tk.Button(root, text="Delete Selected", command=delete_expense, bg="#D84315", fg="white", width=20)
btn_delete.pack(pady=5)
btn_delete.bind("<Enter>", on_enter)
btn_delete.bind("<Leave>", on_leave)

btn_chart = tk.Button(root, text="Show Chart", command=show_chart, bg="#F4511E", fg="white", width=20)
btn_chart.pack(pady=5)
btn_chart.bind("<Enter>", on_enter)
btn_chart.bind("<Leave>", on_leave)

btn_bar = tk.Button(root, text="Bar Chart", command=show_bar_chart, bg="#FF7043", fg="white", width=20)
btn_bar.pack(pady=5)
btn_bar.bind("<Enter>", on_enter)
btn_bar.bind("<Leave>", on_leave)
btn_filter = tk.Button(root, text="Filter by Date", command=filter_by_date, bg="#FF7043", fg="white", width=20)
btn_filter.pack(pady=5)
btn_filter.bind("<Enter>", on_enter)
btn_filter.bind("<Leave>", on_leave)


# Listbox
expense_list = tk.Listbox(root, width=60, height=15)
expense_list.pack(pady=10)

root.mainloop()