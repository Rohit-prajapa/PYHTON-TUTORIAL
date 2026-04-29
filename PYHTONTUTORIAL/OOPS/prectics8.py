class Account:
    def __init__(self,balance,acc_no):
        self.balance=balance
        self.account_no=acc_no
    
    def debit(self,amount):
        self.balance -= amount
        print("amount is debited")
        print("balance is :",self.balance)
    
    def credit(self,amount):
        self.balance+= amount
        print("amount is credited")
        print("balance is :",self.balance)
    
    def get_balance(self):
        return self.balance
        

acc1=Account(10000,1234)
print(acc1.account_no)
print(acc1.balance)

acc1.debit(100)
acc1.credit(1000)