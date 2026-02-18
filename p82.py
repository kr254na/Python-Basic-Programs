s1=input("Enter the string 1:")
s1=''.join(map(lambda x:chr(ord(x)+32) if x>='A' and x<= 'Z' else x,s1))
print(s1)
