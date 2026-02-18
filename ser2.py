n=int(input("Enter the number of terms:"))
sersum=0
for i in range(1,n+1):
    sum=0
    for j in range(1,i+1):
        sum+=j
    sersum+=sum
print("Sum of series:",sersum)
