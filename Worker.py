time=float(input("Enter the time taken:"))
if time>2 and time<3:
    print("Highly Efficient")
elif 3<=time<=4:
    print("Improvement needed")
elif time==4.5:
    print("Training needed")
elif time>5:
    print("Leave the company")
else:
    print("Invalid")
