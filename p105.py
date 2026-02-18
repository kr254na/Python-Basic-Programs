import math
counter=1
while counter!=0:
    try:
        n=int(input("Enter the number:"))
        if n<0:
            raise ValueError
    except:
        print("Invalid Input")
    else:
        print("Square root:",math.sqrt(n))
        counter=0                                                    
