import random
power=0
num=0
for i in range(5):
    num+=random.randrange(0,10)*pow(10,power)
    power+=1
num+=random.randrange(1,10)*pow(10,power)
print("Random OTP:",num)
