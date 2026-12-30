# create account class with 2 attribute - balance and account no.
#  create methods for debit card and printing the balance


class Accout:
    
    def __init__ (self, balance, account_no):
        self.balance = balance
        self.account_no = account_no
    
    def debit (self, amount):
        self.balance -= amount
        print("rs", amount, "was debited")
        print("total balance = ", self.get_balance())

    def credit (self, amount):
        self.balance += amount
        print("rs", amount, "was debited")
        print("total balance = ", self.get_balance())
   

    def get_balance(self):
        return self.balance
        
acc1 = Accout(10000, 12345)
acc1.debit(1000)