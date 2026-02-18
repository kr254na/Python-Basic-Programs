try:
    name=input("Enter the name:")
    lname=name.lower()
    if "kumar" in lname:
        raise NameError
except:
    print("Please quit the program")
else:
    print("Name:",name)
