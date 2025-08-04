import tkinter as tk
from tkinter import messagebox
import csv

# Function to save the contact details to a CSV file
def save_contact():
    name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()
    address = entry_address.get()

    if not name or not email or not phone or not address:
        messagebox.showerror("Input Error", "All fields are required!")
        return

    with open('contacts.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, email, phone, address])

    messagebox.showinfo("Success", "Contact saved successfully!")
    clear_entries()

# Function to clear the entry fields
def clear_entries():
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_address.delete(0, tk.END)

# Setting up the main application window
app = tk.Tk()
app.title("Contact Form")
app.geometry("400x300")

# Creating and placing the labels and entry fields
tk.Label(app, text="Name").grid(row=0, column=0, padx=10, pady=5)
entry_name = tk.Entry(app)
entry_name.grid(row=0, column=1, padx=10, pady=5)

tk.Label(app, text="Email").grid(row=1, column=0, padx=10, pady=5)
entry_email = tk.Entry(app)
entry_email.grid(row=1, column=1, padx=10, pady=5)

tk.Label(app, text="Phone").grid(row=2, column=0, padx=10, pady=5)
entry_phone = tk.Entry(app)
entry_phone.grid(row=2, column=1, padx=10, pady=5)

tk.Label(app, text="Address").grid(row=3, column=0, padx=10, pady=5)
entry_address = tk.Entry(app)
entry_address.grid(row=3, column=1, padx=10, pady=5)

# Creating and placing the submit button
btn_submit = tk.Button(app, text="Submit", command=save_contact)
btn_submit.grid(row=4, columnspan=2, pady=20)

# Starting the application
app.mainloop()