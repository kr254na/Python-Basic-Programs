class AgeError(Exception):
    pass
class NegativeNumberError(AgeError):
    pass
class UnderageError(AgeError):
    pass
class SeniorCitizenError(AgeError):
    pass
while True:
    try:
        age=int(input("Enter the age of the employee:"))
        if age<0:
            raise NegativeNumberError
        elif age<18:
            raise UnderageError
        elif age>40:
            raise SeniorCitizenError
    except NegativeNumberError:
        print('Negative Number Error: Age cannot be a negative number')
    except UnderageError:
        print('Underage Error: Employee is under age')
    except SeniorCitizenError:
        print('Senior Citizen Error: Employee is senior citizen')
    except ValueError:
        print('Value Error: Invalid Input')
    else:
        print('Account Created successfully')
        break
