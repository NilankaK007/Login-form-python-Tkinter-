import tkinter as tk
from tkinter import messagebox
from openpyxl import load_workbook, Workbook
import os

file_path = "login_data.xlsx"
window =tk. Tk()
window.title("Login form")
window.geometry('340x440')
window.configure(bg='black')

def login():
    username=username_entry.get()
    password=password_entry.get()

    if username_entry.get()=='' or password_entry.get()=='':
        messagebox.showerror("Login Failed", "Invalid username or password.")
        return
    
    wb = load_workbook(file_path)
    ws = wb["Sheet1"]
    
    for row in ws.iter_rows(min_row=2, values_only=True):
        user, pwd = row
        if username == user and password == pwd:
            messagebox.showinfo("Login Successful", f"Welcome, {username}!")
            return

    messagebox.showerror("Login Failed", "Invalid username or password.")
      

frame=tk.Frame(bg='black')

label=tk.Label(frame,text='Login',bg='black',fg='white',font=('Arial',30))
label.grid(row=0,column=0,columnspan=2,pady=40,padx=10)

username_label=tk.Label(frame,text='Username',bg='black',fg='white',font=('Arial',16))
username_label.grid(row=1,column=0,padx=10)

username_entry=tk.Entry(frame,font=('Arial',16))
username_entry.grid(row=1,column=1)

password_label=tk.Label(frame,text='Password',bg='black',fg='white',font=('Arial',16))
password_label.grid(row=2,column=0,pady=20)

password_entry=tk.Entry(frame,font=('Arial',16))
password_entry.grid(row=2,column=1)

btn=tk.Button(frame,text='Login',bg='red',fg='white',font=('Arial',16),command=login)
btn.grid(row=3,column=1,pady=30)

frame.pack(pady=50)

window.mainloop()