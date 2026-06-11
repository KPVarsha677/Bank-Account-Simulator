class BankAccount:
    def __init__(self, account_name,account_no,account_PIN,account_balance):
        self.transaction_history =[]
        self.__account_balance = account_balance
        self.account_name = account_name
        self.account_no = account_no
        self.__account_PIN = account_PIN

    def deposit_money(self):
        amt_entered= input("Enter the amount you want to deposit: ")
        self.__account_balance+=float(amt_entered)
        self.transaction_history.append(f"Deposited ₹{amt_entered}")

    def withdraw_money(self):
        amt_entered= float(input("Enter the amount you want to withdraw: "))
        if amt_entered>self.__account_balance:
            print("insufficient funds")
        else:
            self.__account_balance-=float(amt_entered)
            self.transaction_history.append(f"Withdrew ₹{amt_entered}")
    def check_balance(self):
        print("Your balance is: ",self.__account_balance)
    def show_transaction(self):
        print("Transaction history")
        for i in self.transaction_history:
            print(i)


customer1 = BankAccount(input("Enter your account name: "),input("Enter your account number: "),input("Enter your account PIN: "),float(input("Enter your account balance: ")))
print("1.Deposit Money")
print("2.Withdraw Money")
print("3.Check Balance")
print("4.Show Transaction")
print("5.Exit")
while True:
    option=input("Choose an option")

    if option=="1":
        customer1.deposit_money()
    elif option=="2":
        customer1.withdraw_money()
    elif option=="3":
        customer1.check_balance()
    elif option=="4":
        customer1.show_transaction()
    elif option=="5":
        print("THANK YOU")
        break
    else:
        print("Invalid option")



