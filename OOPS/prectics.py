class Account:
    def __init__(self, account_name, balance):
        self.account_name=account_name
        self.balance=balance
    
    def display(self):
        print(f"Account Name: {self.account_name}")
        print(f"Balance: ₹{self.balance}")
    
s1=Account("rohit",50000)
s1.display()