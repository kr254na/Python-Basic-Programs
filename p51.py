for i in range(16,100):
    factor=0
    for j in range(2,i//2):
        if i%j==0:
            factor+=1
    if factor==0:
        print(i)
