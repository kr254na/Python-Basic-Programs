word=input("Enter the string:")
for i in range(len(word)//2):
    if word[i]!=word[len(word)-i-1]:
        print("Not palindrome")
        break
else:
    print("Palindrome")
