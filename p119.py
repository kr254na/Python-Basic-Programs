class string:
    def __init__(self):
        self.str=input("Enter the string:")
    def removeDuplicate(self):
        length=len(self.str)
        i=0
        s=""
        for i in self.str:
            if i not in s:
                s+=i
        self.str=s
        print(self.str)
    def frequency(self):
        d={}
        for i in self.str:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for key,value in d.items():
            print(f"Frequency of {key}={value}")
    def secondlargest(self):
        word=""
        largestword=""
        slargestword=""
        length=0
        largestlength=0
        slargestlength=0
        s=self.str+" "
        for i in s:
            if i==" ":
                if largestlength<length:
                    slargestlength=largestlength
                    largestlength=length
                    slargestword=largestword
                    largestword=word
                elif slargestlength<length<largestlength:
                    slargestword=word
                    slargestlength=length
                length=0
                word=""
            else:
                length+=1
                word+=i
        print("Second Largest Word:",slargestword)
    def secondsmallest(self):
        word=""
        smallestword=""
        ssmallestword=""
        length=0
        smallestlength=99999
        ssmallestlength=99999
        s=self.str+" "
        for i in s:
            if i==" ":
                if smallestlength>length:
                    ssmallestlength=smallestlength
                    smallestlength=length
                    ssmallestword=smallestword
                    smallestword=word
                elif ssmallestlength>length>smallestlength:
                    ssmallestword=word
                    ssmallestlength=length
                length=0
                word=""
            else:
                length+=1
                word+=i
        print("Second Smallest Word:",ssmallestword)
s=string()
while True:
    ch=int(input('''Enter 1 to remove duplicates
Enter 2 to count the frequency of each letter
Enter 3 to display second largest and second smallest words\n'''))
    if ch==1:
        s.removeDuplicate()
    elif ch==2:
        s.frequency()
    elif ch==3:
        s.secondlargest()
        s.secondsmallest()
    else:
        break
