

import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib
from html_dashboard import html_dashboard
from terminal_dashboard import terminal_dashboard


def add_expense(expenses):
    try:
        amount = float(input("Enter the amount: "))
        if amount <= 0:
            print("Enter the amount greater than 0")
            return

        category = input("Enter the category: ").strip()
        if not category:
            print("Category cannot be empty")
            return

        date = datetime.now().strftime("%d/%m/%y")
        expense = (date, category, amount)
        expenses.append(expense)
        print("Expense added successfully!")
    except ValueError:
        print("Enter a valid numeric value")


def show_expense(expenses):
    if len(expenses) == 0:
        print("No expenses added")
        return
    print("\n----- Expenses -----")
    for i, expense in enumerate(expenses, 1):
        print(f"{i}. Date: {expense[0]} | Category: {expense[1]} | Amount: {expense[2]:,.2f}")


def delete_expense(expenses):
    if len(expenses) == 0:
        print("No expenses added")
        return

    show_expense(expenses)

    try:
        index = int(input("\nEnter the number of the expense to delete: ")) - 1
        if index < 0 or index >= len(expenses):
            print("Enter a valid number")
            return

        removed = expenses.pop(index)
        print(f"Removed: Date: {removed[0]} | Category: {removed[1]} | Amount: {removed[2]:,.2f}")
    except ValueError:
        print("Enter a valid number")


def total_expense(expenses):
    total = sum(expense[2] for expense in expenses)
    print(f"\nTotal Expense: {total:,.2f}")


def category_expense(expenses):
    if len(expenses) == 0:
        print("No expenses added")
        return

    categories = set(expense[1] for expense in expenses)
    print("\nCategories:")
    for category in sorted(categories):
        cat_total = sum(e[2] for e in expenses if e[1] == category)
        print(f"  - {category}: {cat_total:,.2f}")


def save_expenses(expenses):
    df = pd.DataFrame(
        expenses,
        columns=["Date", "Category", "Amount"]
    )
    df.to_csv("expenses.csv", index=False)
    print("\nExpenses saved to expenses.csv")


def load_expenses():
    try:
        df = pd.read_csv("expenses.csv")
        expenses = []
        for _, row in df.iterrows():
            expenses.append(
                (
                    str(row["Date"]),
                    str(row["Category"]),
                    float(row["Amount"])
                )
            )
        return expenses
    except Exception:
        return []


def plot_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses to chart")
        return

    df = pd.DataFrame(expenses, columns=["Date", "Category", "Amount"])

    # --- Pie chart: spending by category ---
    category_totals = df.groupby("Category")["Amount"].sum()

    plt.figure(figsize=(6, 6))
    plt.pie(category_totals, labels=category_totals.index, autopct="%1.1f%%")
    plt.title("Spending by Category")
    plt.tight_layout()
    plt.savefig("Category Spending.png")
    plt.close()
    print("Saved chart: Category Spending.png")

    # --- Bar chart: spending by week ---
    df["DateParsed"] = pd.to_datetime(df["Date"], format="%d/%m/%y")
    df["Week"] = df["DateParsed"].dt.strftime("%Y-W%U")
    weekly_totals = df.groupby("Week")["Amount"].sum().sort_index()

    plt.figure(figsize=(8, 5))
    plt.bar(weekly_totals.index, weekly_totals.values, color="steelblue")
    plt.title("Weekly Spending")
    plt.xlabel("Week")
    plt.ylabel("Amount Spent")
    plt.tight_layout()
    plt.savefig("Weekly Spending.png")
    plt.close()
    print("Saved chart: Weekly Spending.png")


def menu(expenses):
    while True:
        print("\n===== EXPENSES TRACKER =====")
        print("1.  Add an expense")
        print("2.  Show all expenses")
        print("3.  Total expenses")
        print("4.  Spending by category")
        print("5.  Save expenses")
        print("6.  Show & save charts")
        print("7.  Delete an expense")
        print("8.  Terminal dashboard")
        print("9.  HTML dashboard")
        print("10. Exit")
        try:
            choice = int(input("\nEnter your choice (1-10): "))
            if choice == 1:
                add_expense(expenses)
            elif choice == 2:
                show_expense(expenses)
            elif choice == 3:
                total_expense(expenses)
            elif choice == 4:
                category_expense(expenses)
            elif choice == 5:
                save_expenses(expenses)
            elif choice == 6:
                plot_expenses(expenses)
            elif choice == 7:
                delete_expense(expenses)
            elif choice == 8:
                terminal_dashboard(expenses)
            elif choice == 9:
                html_dashboard(expenses)
            elif choice == 10:
                save_expenses(expenses)
                print("Exiting Expense Tracker. Goodbye!")
                break
            else:
                print("Enter a number between 1 and 10.")
        except ValueError:
            print("Enter numbers only.")


if __name__ == "__main__":
    expenses = load_expenses()
    menu(expenses)
