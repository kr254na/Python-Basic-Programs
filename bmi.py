weight=float(input("Enter the weight:"))
height=float(input("Enter the height:"))
bmi=weight/(height*height)
print("Nutritional status:",end='')
if bmi<18.5:
    print("Underweight")
elif bmi>=18.5 and bmi<=24.9:
    print("Normal")
elif bmi>=25 and bmi<=29.9:
    print("Overweight")
else:
    print("Obese")
