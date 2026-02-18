class Bill:
    def __init__(self,amount):
        self.amount=amount
    def display_bill(self):
        print(f"The total bill is Rs{self.amount}")
class Cash(Bill):
    def __init__(self,amount):
        super().__init__(amount)
    def pay_bill(self):
        print(f"The bill {self.amount} has been paid in cash")
class Cheque(Bill):
    def __init__(self,amount,cheque_number):
        super().__init__(amount)
        self.cheque_number=cheque_number
    def pay_bill(self):
        print(f'''The bill {self.amount} has been paid in cheque via check number {self.cheque_number}''')
amount=int(input("Enter the bill amount:"))
ch=int(input('''Enter 1 for cash
Enter 2 for cheque
Enter your choice:'''))
if ch==1:
    cash=Cash(amount)
    cash.pay_bill()
elif ch==2:
    cheque_number=int(input("Enter the cheque number:"))
    cheque=Cheque(amount,cheque_number)
    cheque.pay_bill()
else:
    print("Invalid")
