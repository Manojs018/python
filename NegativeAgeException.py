class NegativeAgeException(Exception):
    pass

def stage(age):
    if age < 0:
        raise NegativeAgeException("Age not to be negative")
    elif age >= 0 and age < 19:
        print("Teen")
    elif age >= 19 and age < 50:
        print("Young")
    else:
        print("Old")


age = int(input("Enter a number"))

try:
    stage(age)

except NegativeAgeException as e:
    print(e)