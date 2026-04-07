import tkinter as tk
import mysql.connector

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sapna@123",
    database="expense_tracker"
)

cursor = conn.cursor()

# Save function
def save_expense():
    try:
        amount = float(amount_entry.get())
    except ValueError:
        print("Invalid amount")
        return

    category = category_entry.get()
    date = date_entry.get()

    query = "INSERT INTO expenses (amount, category, date) VALUES (%s, %s, %s)"
    cursor.execute(query, (amount, category, date))
    conn.commit()

    print("Expense Saved!")

# GUI
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x400")

tk.Label(root, text="Expense Tracker", font=("Arial", 18)).pack(pady=10)

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Date (YYYY-MM-DD)").pack()
date_entry = tk.Entry(root)
date_entry.pack()

tk.Button(root, text="Add Expense", command=save_expense).pack(pady=10)

root.mainloop()