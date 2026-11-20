#1. Write a program to compare two numbers and print which is greater.
num1, num2 = 78, 65
if num1 > num2:
    print("num1 is greater than num2")
else:
    print("num2 is greater than num1")

#2. Check if a number is positive, negative, or zero.
number1 = int(input("Enter number to check"))
if number1 < 0:
    print("number1 is negative")
elif number1 == 0:
    print("number1 is zero")
else:
    print("number1 is positive")

#3. Compare two strings &quot;Python&quot; and &quot;python&quot; — what is the result of ==?
print("Python" == "python")

#4. Write a program that checks if a person is eligible to vote (age ≥ 18).


#5. Input three numbers and find the smallest using only comparison operators.
a1 = int(input("Enter first number: "))
a2 = int(input("Enter second number: "))
a3 = int(input("Enter third number: "))

print("number 1 is greater: ",  (a1>a2 and a1>a3))
print("number 2 is greater: ", (a2>a1 and a2>a3))
print("number 3 is greater: ", (a3>a1 and a3>a2))

#6. Check if two floating numbers are equal or not.
float1 = float(input("Enter number 1: "))
float2 = float(input("Enter number 2: "))

print("number 1 is greater: ", (float1>float2))
print("number 2 is greater: ", (float2>float1))
print("number 1 and number 2 are equal", (float1==float2))

#7. Write a program to check if a number is between 100 and 500.
user_num = int(input("Enter your number: "))
print("Number between 100 and 500: ", 100 >= user_num >= 500)

#8. Compare the lengths of two user-input strings.
user_input = input("Enter String: ")
user_input2 = input("Enter String 2: ")

print("length of string 1", len(user_input))
print("length of string 2", len(user_input2))
print(len(user_input) == len(user_input2))

#9. Check if a number is even using a comparison operator and modulus %.

user_num1 = int(input("Enter number to check if even or odd: "))
if 1 == user_num1:
    print("1 is niether even nor odd")
elif user_num1 % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")