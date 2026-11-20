# 1. Write a program to input two numbers and perform all arithmetic operations.
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))

print("Addition: ", num1 + num2)
print("Multiplication: ", num1 * num2)
print("Division: ", num1 / num2)
print("Subtraction: ", num1 - num2)
print("Exponentiation: ", num1 ** num2)
print("Remainder: ", num1 % num2)
print("Floor Division: ", num1 // num2)


# 2. Find the area and perimeter of a rectangle using arithmetic operators.
length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))
print("Area of rectangle: ", length * breadth)
print("Perimeter of rectangle: ", length * breadth * 2)

# 3. Swap two numbers without using a third variable.
swapnum1 = num1
swapnum2 = num2

print("Original Numbers: ", swapnum1, swapnum2)
swapnum1, swapnum2 = swapnum2, swapnum1
print("Swapped Numbers: ", swapnum1, swapnum2)

# 4. Calculate the average of 3 numbers using only + and /.
avgnum1 = int(input("Enter average number: "))
avgnum2 = int(input("Enter average number: "))
avgnum3 = int(input("Enter average number: "))

print("Average of Numbers: ", (avgnum1 + avgnum2 + avgnum3) / 3)

# 5. Given a = 10, b = 3, print the values of a/b, a//b, a%b, a**b.
a = 10
b = 3
print("a/b", a/b)
print("a//b", a//b)
print("a**b", a**b)

# 6. Write a program to convert temperature from Celsius to Fahrenheit using
# arithmetic operators.
Celsius = float(input("Enter Celsius: "))
Fahrenheit = Celsius * 1.8 + 32
print("Celsius: ", Celsius)

# 7. Write a program to calculate the total marks, average, and percentage of 5
# subjects.

a = int(input("Enter number: "))
b = int(input("Enter number: "))
c = int(input("Enter number: "))
d = int(input("Enter number: "))
e = int(input("Enter number: "))
total = a + b + c + d + e
print("Total Marks: ", total)
print("Average: ", total/5)
print("Percentage: ", (total/500) * 100)


# 8. Compute the compound interest using arithmetic operators.
principal = int(input("Enter principal: "))
rate = int(input("Enter rate: "))
time = int(input("Enter time: "))

CI = principal * (1 + rate / 100) ** time
print("Total amount: ", CI)
print("Compound Interest: ", CI - principal)


# 9. Write a Python program that converts total seconds into hours, minutes, and
# seconds.

total_seconds = int(input("Enter the total seconds"))
hours = total_seconds // 3600
total_seconds %= 3600
minutes = total_seconds // 60
total_seconds %= 60
seconds = total_seconds
print(hours,"Hours :", minutes,"Minutes :", seconds,"Seconds")

