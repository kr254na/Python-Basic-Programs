statement=input("Enter the statement:")
statement+=" "
def longestsubstring(statement):
    length=0
    largest=0
    substr=""
    largestsubstr=""
    for i in statement:
        if i==' ':
            for i in substr:
                if i in 'aeiouAEIOU':
                    break
            else:
                if length>largest:
                    largestsubstr=substr
                    largest=length
            length=0
            substr=""
        else:
            substr+=i
            length+=1
    return largestsubstr
print("Longest substring without vowel:",longestsubstring(statement))
lsst=lambda x:x==max(substring,key=len)
print(lsst(statement))
