def interest(principal,rate,time):
    return principal*rate*time/100
def interest(principal,rate=10,time=2):
    return (principal*rate*time)/100
principal=int(input("Enter the principal:"))
rate=int(input("Enter the rate:"))
time=int(input("Enter the number of years:"))
print("Simple Interest: Rs", interest(principal,rate,time))
