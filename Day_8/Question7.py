#WAP tow check whether a person is eligible to vote or not on the basis of age
# and city (Nagpur)

age = int(input("Enter age: "))
city = input("Enter city: ").capitalize()

if age >= 18 and city == "Nagpur":
    print("Person eligible to vote")

else:
    print("Person is not eligible to vote")


