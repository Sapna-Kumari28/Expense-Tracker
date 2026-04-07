import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sapna@123",
    database="expense_tracker"
)

cursor = conn.cursor()

print("✅ Connected successfully!")

# ✅ Function 1
def add_expense():
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("❌ Please enter a valid number!")
        return

    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")

    query = "INSERT INTO expenses (amount, category, date) VALUES (%s, %s, %s)"
    values = (amount, category, date)

    cursor.execute(query, values)
    conn.commit()

    print("✅ Expense added!")


# ✅ Function 2
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    print("\n📋 All Expenses:")
    print("Date       | Category   | Amount")
    print("----------------------------------")

    for row in rows:
        id, amount, category, date = row

        # Format date → DD-MM-YYYY
        formatted_date = date.strftime("%d-%m-%Y")

        print(f"{formatted_date} | {category:<10} | ₹{amount}")

# ✅ Function 3
def total_expense():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print("💰 Total Expense:", total)

def category_wise():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()

    print("\n📊 Category-wise Expenses:")
    print("Category   | Total Amount")
    print("--------------------------")

    for row in rows:
        category, total = row
        print(f"{category:<10} | ₹{total}")

def delete_expense():
    view_expenses()  # show data first

    try:
        exp_id = int(input("\nEnter ID of expense to delete: "))
    except ValueError:
        print("❌ Invalid ID!")
        return

    query = "DELETE FROM expenses WHERE id = %s"
    cursor.execute(query, (exp_id,))
    conn.commit()

    if cursor.rowcount == 0:
        print("❌ No record found with this ID")
    else:
        print("✅ Expense deleted successfully!")

# 🔥 MAIN PROGRAM (ALWAYS AT END)
while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category-wise Expense")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        category_wise()
    elif choice == "5":
        delete_expense()
    elif choice == "6":
        print("Goodbye 👋")
        break
    else:
        print("Invalid choice!")