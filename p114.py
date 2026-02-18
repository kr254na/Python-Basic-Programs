import random
class Bank:
    def __init__(self,accounts):
        while True:
            found=0
            acno=random.randrange(100,1000)
            for key in accounts.items():
                if key==acno:
                    found=1
            if found==0:
                break
        accounts[acno]=0
        print(f"Account created with account number {acno}")
    def deposit(self,accounts):
        try:
            acno=int(input("Enter the account number:"))
            dep=int(input("Enter the deposit amount:"))
        except ValueError:
            print("Invalid Input")
        else:
            try:
                accounts[acno]+=dep
            except KeyError:
                print("No such account exists")
            else:
                print("Deposited successfully")
    def withdraw(self,accounts):
        try:
            acno=int(input("Enter the account number:"))
            wd=int(input("Enter the withdraw amount:"))
        except ValueError:
            print("Invalid Input")
        else:
            try:
                if wd>accounts[acno]:
                    print("Insufficient Balance")
                else:
                    accounts[acno]-=wd
                    print("Withdrawn successfully")
            except KeyError:
                print("No such account exists")
    def display(self,accounts):
        try:
            acno=int(input("Enter the account number:"))
        except ValueError:
            print("Invalid Input")
        else:
            try:
                print(f"Current Bank Balance:{accounts[acno]}")
            except KeyError:
                print("No such account exists")
accounts=dict()
while True:
    print('''Enter 1 to create the account
Enter 2 to deposit the amount
Enter 3 to withdraw the amount
Enter 4 to check the balance
Enter 5 to quit''')
    try:
        ch=int(input())
        if ch==1:
            customer=Bank(accounts)
        elif ch==2:
            try:
                customer.deposit(accounts)
            except:
                print("No accounts exists in Bank")
        elif ch==3:
            try:
                customer.withdraw(accounts)
            except:
                print("No account exists in Bank")
        elif ch==4:
            try:
                customer.display(accounts)
            except:
                print("No account exists in Bank")
        else:
            break
    except:
        print("Invalid Input")
