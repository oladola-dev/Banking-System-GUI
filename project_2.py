# from tkinter import *

# root = Tk()
# entry = Entry()

# class BankSystemGUI():
#     def __init__(self):
#         entry = Entry(font=("verdana", 16, "bold"), width=4)



# from tkinter import *

# root = Tk()

# class BankSystemGUI():
#     def __init__(self, master):
#         user_input= Entry(master, font=("verdana", 16, "bold"), width=10)
#         user_input.grid(row=2,column=1,columnspan=5)
#         self.input.pack()


# app = BankSystemGUI(root)

# root.mainloop()

# bank = BankSystemGUI()


# from tkinter import *

# root = Tk()

# d_label = Label(text="Enter the amount you wants to deposit or withdraw below \n and click the appropriate button", font =("verdana", 16, "bold"), fg="black")
# d_label.grid(row=1, column=1,columnspan=5)

# class BankSystemGUI():
#     def __init__(self, master):
#         self.balance  = 1000
#         self.input = Entry(master, font=("verdana", 16, "bold"), width=10)
#         self.input.grid(row=2, column=1, columnspan=5)
        
#         def deposit(self):
#             d_input = eval(Entry.get(self.user))
#             self.balance += d_input
#             d_label.configure(text="Deposit successful! Your account balance is now{}".format(self.balance))

#             def withdraw(self):
#             d_input = eval(Entry.get(self.user_input))
#             if(d_input>self.balance):
#                 d_label.configure(text="You do not have sufficient balance, \n would you like to request for an overdradt? Yes/No \n")
#                 d_input2 = Entry.get(self.user_input)
#                 if(d_input2 == "Yes"):
#                    d_label.configure(text="Your request is being reviewed")
#                 else:
#                     d_label.configure(text="Please try again later")
#                 else:
#                     self.balance -= d_input
#                     d_label.configure(text="Withdrawal succesful! Your account balance now is{}".format(self.balance))
                    
                
                

# # Create the GUI instance
# app = BankSystemGUI(root)


# deposit_btn = Button(text="deposit", font=("verdana", 18, "bold"), bg="green", command=bank.deposit, fg="black")
# withdrawal_btn = Button(text="withdraw", font=("verdana", 18, "bold"), bg="blue", command=bank.withdraw, fg="blue")


# deposit_btn.grid(row=4,column=1,columnspan=5)
# withdrawal_btn.grid(row=4,column=1,columnspan=5)

# # Start the GUI loop
# root.mainloop()



# from tkinter import *

# root = Tk()
# root.title("OLADOLA BANK")
# root.geometry("700x300")

# d_label = Label(
#     text="Enter the amount you want to deposit or withdraw below\nand click the appropriate button",
#     font=("verdana", 12, "bold"),
#     fg="black"
# )
# d_label.grid(row=0, column=0, columnspan=5, pady=10)

# class BankSystemGUI():
#     def __init__(self, master):
#         self.balance = 1000

#         self.user_input = Entry(master, font=("verdana", 14), width=15)
#         self.user_input.grid(row=1, column=0, columnspan=5, pady=10)

#         self.deposit_btn = Button(
#             text="Deposit",
#             font=("verdana", 12, "bold"),
#             bg="green",
#             fg="white",
#             command=self.deposit
#         )
#         self.deposit_btn.grid(row=2, column=1, padx=5)

#         self.withdraw_btn = Button(
#             text="Withdraw",
#             font=("verdana", 12, "bold"),
#             bg="blue",
#             fg="white",
#             command=self.withdraw
#         )
#         self.withdraw_btn.grid(row=2, column=3, padx=5)

#     def deposit(self):
#         try:
#             amount = int(self.user_input.get())
#             if amount > 0:
#                 self.balance += amount
#                 d_label.config(text=f"Deposit successful! New balance: ₦{self.balance}")
#             else:
#                 d_label.config(text="Amount must be greater than zero.")
#         except ValueError:
#             d_label.config(text="Invalid input. Please enter a valid number.")

#     def withdraw(self):
#         try:
#             amount = int(self.user_input.get())
#             if amount > self.balance:
#                 d_label.config(text="Insufficient funds. Withdrawal denied.")
#             elif amount <= 0:
#                 d_label.config(text="Amount must be greater than zero.")
#             else:
#                 self.balance -= amount
#                 d_label.config(text=f"Withdrawal successful! New balance: ₦{self.balance}")
#         except ValueError:
#             d_label.config(text="Invalid input. Please enter a valid number.")

# # Create the GUI instance
# app = BankSystemGUI(root)

# # Start the GUI loop
# root.mainloop()


# from tkinter import *

# root = Tk()
# root.title("Simple Bank System")

# # Instruction Label
# d_label = Label(
#     text="Enter the amount you want to deposit or withdraw below\nand click the appropriate button",
#     font=("verdana", 16, "bold"),
#     fg="black"
# )
# d_label.grid(row=1, column=1, columnspan=5)

# class BankSystemGUI:
#     def __init__(self, master):
#         self.balance = 1000
        
#         self.input = Entry(master, font=("verdana", 16, "bold"), width=10)
#         self.input.grid(row=2, column=1, columnspan=5)

#     def deposit(self):
#         try:
#             amount = float(self.input.get())
#             self.balance += amount
#             d_label.config(text=f"Deposit successful! Your balance is now ₦{self.balance:.2f}")
#         except ValueError:
#             d_label.config(text="Please enter a valid number.")

#     def withdraw(self):
#         try:
#             amount = float(self.input.get())
#             if amount > self.balance:
#                 d_label.config(text="Insufficient funds! Overdraft not allowed.")
#             else:
#                 self.balance -= amount
#                 d_label.config(text=f"Withdrawal successful! Your balance is now ₦{self.balance:.2f}")
#         except ValueError:
#             d_label.config(text="Please enter a valid number.")

# # Instantiate the class
# bank = BankSystemGUI(root)

# # Deposit and Withdraw Buttons
# deposit_btn = Button(text="Deposit", font=("verdana", 18, "bold"), bg="green", command=bank.deposit, fg="white")
# withdraw_btn = Button(text="Withdraw", font=("verdana", 18, "bold"), bg="blue", command=bank.withdraw, fg="white")

# deposit_btn.grid(row=4, column=1, columnspan=2, pady=10)
# withdraw_btn.grid(row=4, column=3, columnspan=2, pady=10)

# root.mainloop()

from tkinter import *

root = Tk()
root.title("Simple Bank System")

# Instruction Label
d_label = Label(
    text="Enter the amount you want to deposit or withdraw below\nand click the appropriate button",
    font=("verdana", 16, "bold"),
    fg="black"
)
d_label.grid(row=1, column=1, columnspan=5)

class BankSystemGUI:
    def __init__(self, master):
        self.balance = 1000
        self.input = Entry(master, font=("verdana", 16, "bold"))
        self.input.grid(row=2, column=1, columnspan=5)

    def deposit(self):
        user_input = self.input.get()
        print(f"User entered (deposit): {user_input}")  # Debug info
        try:
            amount = float(user_input)
            self.balance += amount
            d_label.config(text=f"Deposit successful! Your balance is now ₦{self.balance:.2f}")
            print(f"Deposit successful: ₦{amount:.2f}")
            print(f"New Balance: ₦{self.balance:.2f}")
        except ValueError:
            d_label.config(text="Please enter a valid number.")
            print("Error: Invalid input for deposit")

    def withdraw(self):
        user_input = self.input.get()
        print(f"User entered (withdraw): {user_input}")  # Debug info
        try:
            amount = float(user_input)
            if amount > self.balance:
                d_label.config(text="Insufficient funds! Overdraft not allowed.")
                print(f"Withdrawal failed: Insufficient funds for ₦{amount:.2f}")
            else:
                self.balance -= amount
                d_label.config(text=f"Withdrawal successful! Your balance is now ₦{self.balance:.2f}")
                print(f"Withdrawal successful: ₦{amount:.2f}")
                print(f"New Balance: ₦{self.balance:.2f}")
        except ValueError:
            d_label.config(text="Please enter a valid number.")
            print("Error: Invalid input for withdrawal")

# Instantiate the class
bank = BankSystemGUI(root)

# Buttons
deposit_btn = Button(text="Deposit", font=("verdana", 18, "bold"), bg="green", command=bank.deposit, fg="white")
withdraw_btn = Button(text="Withdraw", font=("verdana", 18, "bold"), bg="blue", command=bank.withdraw, fg="white")

deposit_btn.grid(row=4, column=1, columnspan=2, pady=10)
withdraw_btn.grid(row=4, column=3, columnspan=2, pady=10)

root.mainloop()