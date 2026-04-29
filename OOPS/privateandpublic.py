class Account:
    def __init__(self, account_no,account_password):
        self.account_no=account_no
        self.__account_password=account_password

    def reset_password(self):
        print(self.__account_password)

acc1=Account("12345","abcde")
print(acc1.account_no)
acc1.reset_password()  
