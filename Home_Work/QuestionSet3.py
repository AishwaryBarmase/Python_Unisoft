# 1. Check if a number is between 1 and 10.
user_num = int(input("Enter a number between 1 and 10: "))
if 0 > user_num or user_num >= 10:
    print("Number is between 1 and 10")

# 2. Check if a number is divisible by both 3 and 5.
user_num2 = int(input("Enter a number: "))
if user_num2 % 5 and user_num2 % 3:
    print("Number is divisible by 5 and 3")

# 3. Check if a number is divisible by 3 or 5.
user_num3 = int(input("Enter a number: "))
if user_num3 % 15:
    print("Number is divisible by both 3 and 5")
elif user_num3 % 3:
    print("Number is divisible by 5")
elif user_num % 5:
    print("Number is divisible by 5")
else:
    print("Number is not divisble by 5 or 3")

# 4. Check if a given year is a leap year.
user_year = int(input("Enter a year: "))
if user_year % 400 or (user_year % 4 == 0 and user_year % 100 != 0):
    print("Given year is a leap year")
else:
    print("Given year is not a leap year")

# 5. Write a program that checks if a person is eligible to donate blood:
# (age ≥ 18 and weight ≥ 50).
user_age = int(input("Enter an age: "))
user_weight = float(input("Enter a weight: "))
if 18 >= user_age <=65 and 50 >= user_weight >= 150:
    print("Person is eligible to Donate Blood")
else:
    print("Person is not eligible to Donate Blood")

# 6. Check if a number is not between 10 and 20.

user_num4 = int(input("Enter a number: "))
if not user_num4 <= 20 and user_num4 >=10:
    print("Number is not between 10 and 20")

# 7. Combine relational and logical operators to check if a number lies between
# two values.

user_num5 = int(input("Enter a number: "))
value1 = int(input("Enter first value: "))
value2 = int(input("Enter second value: "))
if user_num5 >= value1 and user_num5 <= value2:
    print("The number lies between two values")


# 8. Check if either username or password is empty.

user_name = ""
password = ""
if user_name == "":
    print("Username is empty")
if password == "":
    print("Password is empty")

# 9. Write a one-liner to print &quot;Valid&quot; if a number is positive and &quot;Invalid&quot;
# otherwise.

user_num6 = int(input("Enter a number: "))
if user_num6 > 0:
    print("Given number is positive")
else:
    print("Given number is negative")