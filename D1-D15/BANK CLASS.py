class BankAccount:
    def __init__(self,owner,balane=0):
        self.owner=owner
        self.balance=balane
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"Deposited: {amount}. New Balance: {self.balance} for {self.owner}")
        else:
            print("Deposit amount must be positive.")
    def withdraw(self,amount):
        if amount>0:
            if amount<=self.balance:
                self.balance-=amount
                print(f"Withdrew: {amount}. New Balance: {self.balance}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")
    def show_balance(self):
        print(f"Current Balance is : {self.balance} for {self.owner}")
    
# Example usage:
account = BankAccount("Alice", 100)
account2= BankAccount("wahab",1000000000000)
account2.show_balance()
account.deposit(50)
account.withdraw(30)
account.withdraw(150)
account.show_balance()
account.deposit(-20)
account.withdraw(-10)
print(account.balance)



# class Rectangle:
#     def __init__(self,w,h):
#         self.width=w
#         self.height=h
#     def area(self):
#         return self.height*self.width
#     def perimeter(self):
#         return 2*(self.height+self.width)
    
# obj=Rectangle(2,4)
# print(obj.area(),type(obj.area()))


# class Trading:
#     def __init__(self,type,pair):
#         self.type=type
#         self.pair=pair
#     def entry_model(self,opp):
#         if opp=="breakout":
#             print(f"For {self.pair} in {self.type} wait for proper BREAK OF SUPPORT N RESSISTANCE and the market to Retest is best.")
#         else:
#             print("Invalid Entry model")
            
# fxcm=Trading("forex","XAUUSD")
# fxcm.entry_model("breakout")
# fxcm.entry_model("smth")