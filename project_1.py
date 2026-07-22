#how To Write And Read In Python
# Step 1: Create and write to the file
# with open("open.txt", "w") as file:
#     file.write("Hello! This is a test file created with Python.\n")
#     file.write("You can write multiple lines like this.\n")
#     file.write("I love writing python.\n")
    

# Step 2: Read the content of the file
# with open("open.txt", "r") as file:
#     contents = file.read()
#     convert = contents.split("\n")
#     print("File Contents:\n")
#     print(contents)


#Split is used to convert things to Array
# with open("open.txt", "r") as file:
#     contents = file.read()
#     convert = contents.split("\n")
#     # print("File Contents:\n")
#     print(convert)
    
#     #For Loop
# for each_record in convert:
#         split_2 = each_record.split(" ")
#         print(split_2)
        
# #Getting average
# # Step 1: Create and write to the file
# with open("open.txt", "w") as file:
#     file.write("Ada 30 40 20\n")
#     file.write("John 60 70 65\n")
#     file.write("Grace 45 50 35\n")

# # Step 2: Read the file and process
# with open("open.txt", "r") as file:
#     contents = file.read()
#     convert = contents.split("\n")
#     print("All Lines in File:\n", convert)

#     # For Loop
#     for each_record in convert:
#         split_2 = each_record.split(" ")
#         print("Split Line:", split_2)
        
#         if len(split_2) >= 4:
#             # Getting average
#             the_sum = int(split_2[1]) + int(split_2[2]) + int(split_2[3])
#             ave = the_sum / 3

#             print(f"{split_2[0]}'s average is {ave:.2f}")

#             if ave > 50:
#                 print("Result: Student Failed\n")
#             else:
#                 print("Result: Student Passed\n")
#         else:
#             print("Skipped invalid line:", each_record)





#Bank Project 

# class BankSystem():
#     def __init__(self, balance):
#         self.balance = 1000
        
#     def deposit(self):
#         confirm_deposit = input("Do you wants to deposit? Yes/No \n")
#         if (confirm_deposit == "Yes"):
#             deposit_amount = eval(input("How much do you want to deposit? \n"))
#             self.balance += deposit_amount
#             print("Deposit was successful. New amount is {}".format(self.balance))
            
#         def withdraw(self):
#             confirm_withdraw = input("Do you want to withdraw? Yes/No \n")
#             if(confirm_withdraw == "Yes"):
#                 withdraw_amount = eval(print("How much do you wants to withraw? \n"))
#                 if(withdraw_amount > self.balance):
#                     confirm_overdraft = print("You do not have sufficient balance to complete this transaction.\n Would you like to request an overdraft? Yes/No")
#                     if(confirm_overdraft == "Yes"):
#                         print("Your request is being reviewed and an email will be sent to you soon")
#                 else:
#                     self.balance == withdraw_amount
#                     print("You have successfully withdraw. Your new Amount is{}".format(self.balance))
                    
                    
# bank = BankSystem()
# bank.deposit()
# bank.withdraw()
                
                
                
#     #BANK PROJECT
# class BankSystem:
#     def __init__(self):
#         self.balance = 1000

#     def deposit(self):
#         amount = float(input("Enter amount to deposit: "))
#         self.balance += amount
#         print(f"Deposit successful. New balance: ₦{self.balance:.2f}")

#     def withdraw(self):
#         amount = float(input("Enter amount to withdraw: "))
#         if amount > self.balance:
#             choice = input("Insufficient funds. Request overdraft? Yes/No: ")
#             if choice.lower() == "yes":
#                 print("Overdraft request sent. You will be contacted via email.")
#             else:
#                 print("Withdrawal cancelled.")
#         else:
#             self.balance -= amount
#             print(f"Withdrawal successful. New balance: ₦{self.balance:.2f}")

#     def check_balance(self):
#         print(f"Your current balance is: ₦{self.balance:.2f}")

#     def run(self):
#         while True:
#             print("\nWelcome to OLADOLA Bank")
#             print("1. Deposit")
#             print("2. Withdraw")
#             print("3. Check Balance")
#             print("4. Exit")
#             choice = input("Select an option (1-4):")

#             if choice == '1':
#                 self.deposit()
#             elif choice == '2':
#                 self.withdraw()
#             elif choice == '3':
#                 self.check_balance()
#             elif choice == '4':
#                 print("Thanks for banking with us!")
#                 break
#             else:
#                 print("Invalid option. Please choose again.")


# # Run the app
# bank = BankSystem()
# bank.run()


#USING PRINT INSTEAD OF FLOAT
class BankSystem:
    def __init__(self):
        self.balance = 1000

    def deposit(self):
        print("Enter amount to deposit:")
        amount = int(input())
        if amount > 0:
            self.balance += amount
            print("Deposit successful. New balance: ₦{}".format(self.balance))
        else:
            print("Amount must be greater than 0.")

    def withdraw(self):
        print("Enter amount to withdraw:")
        amount = int(input())
        if amount > self.balance:
            print("Insufficient funds. Request overdraft? Yes/No:")
            choice = input()
            if choice.lower() == "yes":
                print("Overdraft request sent. You will be contacted via email.")
            else:
                print("Withdrawal cancelled.")
        elif amount > 0:
            self.balance -= amount
            print("Withdrawal successful. New balance: ₦{}".format(self.balance))
        else:
            print("Amount must be greater than 0.")

    def check_balance(self):
        print("Your current balance is: ₦{}".format(self.balance))

    def run(self):
        while True:
            print("\nWelcome to OLADOLA Bank")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Exit")
            print("Select an option (1-4):")
            choice = input()

            if choice == '1':
                self.deposit()
            elif choice == '2':
                self.withdraw()
            elif choice == '3':
                self.check_balance()
            elif choice == '4':
                print("Thanks for banking with us!")
                break
            else:
                print("Invalid option. Please choose again.")

bank = BankSystem()
bank.run()




# class BankSystem:
#     def __init__(self, balance):
#         self.balance = balance  # Use the balance passed to the constructor

#     def deposit(self):
#         confirm_deposit = input("Do you want to deposit? Yes/No \n")
#         if confirm_deposit.lower() == "yes":
#             deposit_amount = float(input("How much do you want to deposit? \n"))
#             self.balance += deposit_amount
#             print("Deposit was successful. New balance is: ₦{:.2f}".format(self.balance))

#     def withdraw(self):
#         confirm_withdraw = input("Do you want to withdraw? Yes/No \n")
#         if confirm_withdraw.lower() == "yes":
#             withdraw_amount = float(input("How much do you want to withdraw? \n"))
#             if withdraw_amount > self.balance:
#                 confirm_overdraft = input(
#                     "You do not have sufficient balance to complete this transaction.\n"
#                     "Would you like to request an overdraft? Yes/No\n"
#                 )
#                 if confirm_overdraft.lower() == "yes":
#                     print("Your request is being reviewed and an email will be sent to you soon.")
#             else:
#                 self.balance -= withdraw_amount
#                 print("You have successfully withdrawn. Your new balance is: ₦{:.2f}".format(self.balance))


# # Create an instance and run
# bank = BankSystem(1000)  # Initial balance is 1000
# bank.deposit()
# bank.withdraw()


#USING PRINT INSTEAD OF FLOAT
# class BankSystem:
#     def __init__(self, balance):
#         self.balance = balance

#     def deposit(self):
#         confirm_deposit = input("Do you want to deposit? Yes/No\n")
#         if confirm_deposit.lower() == "yes":
#             amount_input = input("How much do you want to deposit?\n")
#             if amount_input.isdigit():
#                 deposit_amount = int(amount_input)
#                 self.balance += deposit_amount
#                 print("Deposit was successful. New balance is: ₦{}".format(self.balance))
#             else:
#                 print("Invalid amount. Please enter numbers only.")

#     def withdraw(self):
#         confirm_withdraw = input("Do you want to withdraw? Yes/No\n")
#         if confirm_withdraw.lower() == "yes":
#             amount_input = input("How much do you want to withdraw?\n")
#             if amount_input.isdigit():
#                 withdraw_amount = int(amount_input)
#                 if withdraw_amount > self.balance:
#                     overdraft = input(
#                         "Insufficient balance.\nWould you like to request an overdraft? Yes/No\n"
#                     )
#                     if overdraft.lower() == "yes":
#                         print("Your overdraft request is being reviewed. You’ll receive an email soon.")
#                 else:
#                     self.balance -= withdraw_amount
#                     print("Withdrawal successful. New balance is: ₦{}".format(self.balance))
#             else:
#                 print("Invalid amount. Please enter numbers only.")


# # Create bank object and run
# bank = BankSystem(1000)  # Starting balance
# bank.deposit()
# bank.withdraw()
