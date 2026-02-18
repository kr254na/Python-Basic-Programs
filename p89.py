while(1):
    s=input("Enter the string:")
    print("Enter 1 to count lower and upper case and convert lower to uppercase")
    print("Enter 2 for Panagram")
    print("Enter 3 for Anagram")
    print("Enter 4 to exit")
    ch=int(input())
    if ch==1:
          lower=len(list(filter(lambda x: 96<ord(x)<123,s)))
          print("No. of lower case characters:",lower)
          upper=len(list(filter(lambda x: 64<ord(x)<91,s)))
          print("No. of upper case characters:",upper)
          def inner():
            newstring=''.join(map(lambda x: chr(ord(x)-32) if 96<ord(x)<123 else x,s))
            print("New String:",newstring)
          inner()
    elif ch==2:
        panagram=lambda x:all(chr(i) in s.upper() for i in range(65,91))
        if panagram(s):
            print("Panagram")
        else:
            print("Not Panagram")
    elif ch==3:
        s1=input("Enter another word:")
        if sorted(s1,key=lambda x:x)==sorted(s,key=lambda x:x):
            print("Anagrams")
        else:
            print("Not the Anagrams")
    else:
        print("Program Terminated")
        break;
