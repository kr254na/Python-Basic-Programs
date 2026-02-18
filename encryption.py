statement=input("Enter the statement:")
key=int(input("Enter the key value:"))
encrypted=""
decrypted=""
for i in statement:
    if ord(i)>=97 and ord(i)<=122:
        encrypted+=chr(ord(i)-32+key)
    elif ord(i)>=65 and ord(i)<=90:
        encrypted+=chr(ord(i)+32+key)
    elif ord(i)>=48 and ord(i)<=57:
        encrypted+=chr(ord(i)+key)
    else:
        encrypted+=i
print("Encrypted string:",encrypted)
for i in encrypted:
    if ord(i)>=97+key and ord(i)<=122+key:
        decrypted+=chr(ord(i)-32-key)
    elif ord(i)>=65+key and ord(i)<=90+key:
        decrypted+=chr(ord(i)+32-key)
    elif ord(i)>=48+key and ord(i)<=57+key:
        decrypted+=chr(ord(i)-key)
    else:
        decrypted+=i
print("Decrypted string:",decrypted)
