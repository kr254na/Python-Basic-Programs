hardness=float(input("Enter the hardness:"))
carbon=float(input("Enter the carbon content:"))
strength=float(input("Enter the tensile strength:"))
if hardness>50 and  carbon<0.7 and strength>5600:
    grade=10
elif hardness>50 and  carbon<0.7:
    grade=9
elif carbon<0.7 and strength>5600:
    grade=8
elif hardness>50 and strength>5600:
    grade=7
elif hardness<=50 and carbon>=0.7 and strength<=5600:
    grade=5
else:
    grade=6
print("Grade:",grade)
