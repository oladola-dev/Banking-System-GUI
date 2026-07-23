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
        print(f"User entered (deposit): {user_input}")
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
        print(f"User entered (withdraw): {user_input}")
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