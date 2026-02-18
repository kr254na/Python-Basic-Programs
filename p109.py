print('''Enter 1 to create the file
Enter 2 to write the file
Enter 3 to display the contents of file
Enter 4 to count vowels
Enter 5 to count words and characters''')
choice=int(input())
if choice==1:
    try:
        filename=input("Enter the filename:")
        f=open(filename,"w")
        f.close()
    except:
        print("File cannot be created")
elif choice==2:
    try:
        filename=input("Enter the filename:")
        f=open(filename,"w")
        f.write(input("Enter the text:"))
        f.close()
    except:
        print("File cannot be opened")
elif choice==3:
    try:
        filename=input("Enter the filename:")
        f=open(filename,"r")
        print(f.read())
    except:
        print("No such file exists")
elif choice==4:
    try:
        filename=input("Enter the filename:")
        f=open(filename,"r")
        vowels=0
        for i in f.read():
            if i in "AEIOUaeiou":
                vowels+=1
        print("Total vowels:",vowels)
        f.close()
    except:
        print("File cannot be opened")
elif choice==5:
    try:
        filename=input("Enter the filename:")
        f=open(filename,"r")
        characters=0
        words=0
        for i in f.read():
            characters+=1
            if i==chr(32):
                 words+=1
        if characters!=0:
            words+=1
        print("Total characters:",characters)
        print("Total words:",words)
    except:
        print("File cannot be opened")
else:
    print("Invalid choice")
    
    
    
