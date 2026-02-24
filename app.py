# import tkinter as tk
# from tkinter import messagebox
# from pathlib import Path
# import json
# import random
# import string

# class Bank:
#     database = 'database.json'
#     data = []

#     try:
#         if Path(database).exists():
#             with open(database) as fs:
#                 data = json.loads(fs.read())
#         else:
#             print("Database not found, starting fresh...")
#     except Exception as err:
#         print(f"An error occurred: {err}")

#     @classmethod
#     def update(cls):
#         with open(cls.database, 'w') as fs:
#             fs.write(json.dumps(cls.data))

#     @staticmethod
#     def accountno():
#         alpha = random.choices(string.ascii_letters, k=5)
#         digits = random.choices(string.digits, k=4)
#         id = alpha + digits
#         random.shuffle(id)
#         return "".join(id)

#     def createaccount(self, name, email, phone, pin):
#         d = {
#             "name": name,
#             "email": email,
#             "phone No.": phone,
#             "pin": pin,
#             "Account No.": Bank.accountno(),
#             "balance": 0
#         }
#         Bank.data.append(d)
#         Bank.update()
#         return d["Account No."]

# # ---------------- GUI -----------------

# bank = Bank()

# root = tk.Tk()
# root.title("💎 Bubble Bank Management System 💎")
# root.geometry("500x400")
# root.configure(bg="#e0f7fa")

# def create_account_ui():
#     def submit():
#         name = entry_name.get()
#         email = entry_email.get()
#         phone = entry_phone.get()
#         pin = entry_pin.get()
#         if len(pin) != 4 or not pin.isdigit():
#             messagebox.showerror("Error", "PIN must be 4 digits")
#             return
#         if len(phone) != 10 or not phone.isdigit():
#             messagebox.showerror("Error", "Phone must be 10 digits")
#             return
#         acc_no = bank.createaccount(name, email, int(phone), int(pin))
#         messagebox.showinfo("Success", f"Account created!\nYour Account No: {acc_no}")

#     win = tk.Toplevel(root)
#     win.title("Create Account")
#     win.configure(bg="#fce4ec")

#     tk.Label(win, text="Name:", bg="#fce4ec").pack()
#     entry_name = tk.Entry(win)
#     entry_name.pack()

#     tk.Label(win, text="Email:", bg="#fce4ec").pack()
#     entry_email = tk.Entry(win)
#     entry_email.pack()

#     tk.Label(win, text="Phone:", bg="#fce4ec").pack()
#     entry_phone = tk.Entry(win)
#     entry_phone.pack()

#     tk.Label(win, text="PIN (4 digits):", bg="#fce4ec").pack()
#     entry_pin = tk.Entry(win, show="*")
#     entry_pin.pack()

#     tk.Button(win, text="Submit", bg="#80deea", command=submit).pack(pady=10)

# # Main Menu Buttons
# tk.Label(root, text="Welcome to Bubble Bank 💎", font=("Arial", 16, "bold"), bg="#e0f7fa").pack(pady=20)

# tk.Button(root, text="Create Account", bg="#80deea", width=20, command=create_account_ui).pack(pady=10)
# tk.Button(root, text="Deposit Money", bg="#80deea", width=20).pack(pady=10)
# tk.Button(root, text="Withdraw Money", bg="#80deea", width=20).pack(pady=10)
# tk.Button(root, text="View Details", bg="#80deea", width=20).pack(pady=10)
# tk.Button(root, text="Update Details", bg="#80deea", width=20).pack(pady=10)
# tk.Button(root, text="Delete Account", bg="#80deea", width=20).pack(pady=10)

# root.mainloop()

# root = tk.Tk()
# root.title("✨ Bank Management System ✨")
# root.geometry("600x500")
# root.configure(bg="#c8e6c9")  # Mint green background

# # Title
# tk.Label(root, text="💎 Bank Management System 💎", 
#          font=("Arial", 20, "bold"), bg="#c8e6c9", fg="#006064").pack(pady=20)

# # Frame with white bubble look
# frame = tk.Frame(root, bg="#ffffff", bd=5, relief="ridge")
# frame.place(relx=0.5, rely=0.5, anchor="center")

# # Bubble-styled buttons
# tk.Button(frame, text="Create Account", bg="#80deea", width=20).pack(pady=5)
# tk.Button(frame, text="Deposit Money", bg="#fce4ec", width=20).pack(pady=5)
# tk.Button(frame, text="Withdraw Money", bg="#e1bee7", width=20).pack(pady=5)
# tk.Button(frame, text="View Details", bg="#fff9c4", width=20).pack(pady=5)
# tk.Button(frame, text="Update Details", bg="#80deea", width=20).pack(pady=5)
# tk.Button(frame, text="Delete Account", bg="#fce4ec", width=20).pack(pady=5)

import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import json
import random
import string

class Bank:
    database = 'database.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("Database not found, starting fresh...")
    except Exception as err:
        print(f"An error occurred: {err}")

    @classmethod
    def update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))

    @staticmethod
    def accountno():
        alpha = random.choices(string.ascii_letters, k=5)
        digits = random.choices(string.digits, k=4)
        id = alpha + digits
        random.shuffle(id)
        return "".join(id)

    def createaccount(self, name, email, phone, pin):
        d = {
            "name": name,
            "email": email,
            "phone No.": phone,
            "pin": pin,
            "Account No.": Bank.accountno(),
            "balance": 0
        }
        Bank.data.append(d)
        Bank.update()
        return d["Account No."]

bank = Bank()

# ---------------- UI -----------------
root = tk.Tk()
root.title("✨ Bank Management System ✨")
root.geometry("600x500")
root.configure(bg="#e0f7fa")

# Title
tk.Label(root, text="💎 Bank Management System 💎", 
         font=("Arial", 20, "bold"), bg="#e0f7fa", fg="#006064").pack(pady=20)

# Frame for buttons
frame = tk.Frame(root, bg="#ffffff", bd=5, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center")

def create_account_ui():
    def submit():
        name = entry_name.get()
        email = entry_email.get()
        phone = entry_phone.get()
        pin = entry_pin.get()
        if len(pin) != 4 or not pin.isdigit():
            messagebox.showerror("Error", "PIN must be 4 digits")
            return
        if len(phone) != 10 or not phone.isdigit():
            messagebox.showerror("Error", "Phone must be 10 digits")
            return
        acc_no = bank.createaccount(name, email, int(phone), int(pin))
        messagebox.showinfo("Success", f"Account created!\nYour Account No: {acc_no}")

    win = tk.Toplevel(root)
    win.title("Create Account")
    win.configure(bg="#fce4ec")

    tk.Label(win, text="Name:", bg="#fce4ec").pack()
    entry_name = tk.Entry(win)
    entry_name.pack()

    tk.Label(win, text="Email:", bg="#fce4ec").pack()
    entry_email = tk.Entry(win)
    entry_email.pack()

    tk.Label(win, text="Phone:", bg="#fce4ec").pack()
    entry_phone = tk.Entry(win)
    entry_phone.pack()

    tk.Label(win, text="PIN (4 digits):", bg="#fce4ec").pack()
    entry_pin = tk.Entry(win, show="*")
    entry_pin.pack()

    tk.Button(win, text="Submit", bg="#80deea", command=submit).pack(pady=10)

# Bubble-styled buttons
tk.Button(frame, text="Create Account", bg="#80deea", width=20, command=create_account_ui).pack(pady=5)
tk.Button(frame, text="Deposit Money", bg="#80deea", width=20).pack(pady=5)
tk.Button(frame, text="Withdraw Money", bg="#80deea", width=20).pack(pady=5)
tk.Button(frame, text="View Details", bg="#80deea", width=20).pack(pady=5)
tk.Button(frame, text="Update Details", bg="#80deea", width=20).pack(pady=5)
tk.Button(frame, text="Delete Account", bg="#80deea", width=20).pack(pady=5)

root.mainloop()