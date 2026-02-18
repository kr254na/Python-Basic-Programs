t1=()
for i in range(1,27):
    a=chr(i+96)
    a*=i
    t1+=(a,)
print("Tuple:",t1)
