from database import init_db, connect 
from datetime import datetime

init_db()

def add_transaction():
    t_type = input("Enter type (Income/Expense): ").strip().capitalize()
    amount = float(input("Enter amount: "))
    description = input("Enter description: ").strip()
    date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions(type, amount, description, date)
        VAULES (?, ?, ?, ?)
    """, (t_type, amount, description, date))
    conn.commit()
    conn.close()
    print("Transaction added successfully!\n")

def view_transactions():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions ORDER BY id  DESC")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No transactions found.\n")
        return
    print("\n--- Transactions ---")
    for row in rows:
        print(f"ID: {row[0]} | Type: {row[1]} | Amount: {row[2]} | Desc: {row[3]} | Date: {row[4]}")
    print()

def show_balance():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELEECT SUM(amount) FROM transactions WHERE type= 'Income'")
    income = cursor.fetchone()[0] or 0

    cursor.execute("SELEECT SUM(amount) FROM transactions WHERE type= 'Expense'")
    expense = cursor.fetchone()[0] or 0

    conn.close()
    balance = income - expense

    print("\n--- Balance Summary ---")
    print(f"Total Income  : {income}")
    print(f"Total Expense : {expense}")
    print(f"Balance       : {balance}\n")

def delete_transaction():
    view_transactions()
    t_id = input("Enterr transaction ID to Delete: ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transactions WHERE id = ?", (t_id,))
    conn.commit()
    conn.close()

    print("Transaction deleted successfully!\n")

def main():
    while True:
        print("=== MINI ACCOUNTING SYSTEM ===")
        print("1. Add Transaction")
        print("2. View Transaction")
        print("3. Show Balance")
        print("4. Delete Transaction")
        print("5. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            show_balance()
        elif choice == "4":
            delete_transaction()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
