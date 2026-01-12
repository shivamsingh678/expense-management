#First I imported tkinter for GUI and ttk for Treeview table.
#I also defined a file name to store expense data permanently.
import tkinter as tk
from tkinter import ttk
FILE_NAME = "expenses.txt"

#Then I created the main application window using Tkinter and set the title and size.
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x300")

#After that I created input fields using Labels and Entry widgets
#so the user can enter date, name, category, and amount.
tk.Label(root, text="Date").pack()
date_entry = tk .Entry(root)
date_entry.pack()

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Category").pack()
Category_entry = tk.Entry(root)
Category_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

#I used Treeview to display expenses in tabular format.
#It has four columns: Date, Name, Category, and Amount.

columns = ("Date", "Name", "Category", "Amount")

expense_table = ttk.Treeview(root,column= columns, show="headings")
expense_table.heading("Date", text="Date")
expense_table.heading("Name", text="Name")
expense_table.heading("Category",text="Category")
expense_table.heading("Amount",text="Amount" )

expense_table.pack(pady=10)

#This function reads data from the file and loads old expenses into the table
#when the application starts.

def load_expenses():
    try:
        file = open(FILE_NAME, "r")
        for line in file:
            data = line.strip().split(" | ")
            expense_table.insert("", "end", values = data)
        file.close()
    except FileNotFoundError:
        pass 

#This function collects input values, saves them into the file,
#and also inserts the data into the Treeview table.           

def save_expense():

    
    date = date_entry.get()
    name = name_entry.get()
    Category = Category_entry.get()
    amount = amount_entry.get()

    file = open(FILE_NAME, "a")
    file.write(date + " | " + name + " | " + Category + " | " + amount + "\n")
    file.close()

    expense_table.insert("" , "end", values=(date, name, Category, amount))

#This function deletes the selected expense from the table
#when the delete button is clicked.    

def delete_expense():
        selected_item = expense_table.selection()

        if not selected_item:
            return
        for item in selected_item:
            expense_table.delete(item)

        total_tabel = tk.Label(root, text="Total Expense: 0", font=("Arial", 12, "bold"))
        total_label.pack(pady = 5)

#This function loops through all table rows,
#adds the amount column, and displays the total expense.       

def total_expense():
     total = 0
     for item in expense_table.get_children():
          values = expense_table.item(item,"values")
          total += int(values[3].strip())
          total_label.config(text=f"Total Expense: {[total]}")      


       
submit_btn = tk.Button(root, text="Submit Expense", command=save_expense)
submit_btn.pack(pady = 10)

delete_btn = tk.Button(root, text="Delete Expense", command=delete_expense)
delete_btn.pack(pady = 10)

total_btn = tk.Button(root, text="Total Expense", command = total_expense)
total_btn.pack(pady = 5)

load_expenses()
root.mainloop()