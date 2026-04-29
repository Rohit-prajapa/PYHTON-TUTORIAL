class Account:
    def __init__(self, account_name, balance):
        self.account_name=account_name
        self.balance=balance
    
    def credit(self,amount):
        self.balance+=amount
        print("credited successfully")
        self.display_balance()
    
    def debit(self,amount):
        if amount>self.balance:
            print("insufficient balance")
        else:
            self.balance-=amount
            print("debited successfully")
            self.display_balance()

    def display_balance(self):
        print(f"current balance: {self.balance}")


s1=Account("rohit",50000)
s1.credit(1000)
s1.debit(2000)
s1.debit(3000)
s1.credit(4000)


