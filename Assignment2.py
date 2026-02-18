str='MyBlog'
a=''
for i in range(len(str)):
    print(i*str[i])
s='My'
s1='Blog'
s2=s[:1]+s1[len(s1)-1:]
print(s2)
str1="Python"
for i in str1:
    print(i)
    print(i,end='')
S="Welcome to my Blog"
print(S[2:3])
print(S[2:10])
print(S[-2:])
print(S[-10:-2:2])
a='Hello@Python'
n=len(a)
m=''
for i in range(0,n):
    if(a[i]>='a' and a[i]<='m'):
        m=m+a[i].upper()
    elif(a[i]>='n' and a[i]<='z'):
        m=m+a[i-1]
    elif a[i].isupper():
        m=m+a[i].lower()
    else:
        m=m+'#'
print(m)
string='cbse exam 2021'
count=0
for letter in string:
    if letter in 'ae':
        count+=1
print(count)
text='ABCD'
number='1357'
i=0
s=''
while i<len(text):
    s=s+text[i]+number[len(number)-i-1]
    i+=1
print(s)
word='banana'
if word[0] in "aeiou":
    word+='yay'
else:
    word=word[1:]+word[0]+'ay'
print(word)
list1=[0,2,5,1]
str1="7"
for i in list1:
    str1=str1+i
print(str1)
