# A customer buys 3 items costing $499 each. There is a delivery charge of $50. Calculate the total bill.

item_cost = 499
delivery_charges = 50
No_of_items = int(input("Enter the number of items: "))
Total_Bill = (item_cost * No_of_items)

print("Your total bill is: ", Total_Bill + delivery_charges)

# A user has 5 GB Data. He uses 1.25 GB  every day. Write a program using artihmetic operators to
# find how much data is left after 3 days.

Total_Data = 5
Daily_Usage = 1.25
total_days = int(input("Enter the number of days: "))
data_left = Total_Data - (Daily_Usage * total_days)
print(data_left)

#45 books are distirbuted equally among 6 students. How many books does each student gets?

total_books = 45
total_students = 6
print("Each students gets: ", total_books / total_students)

# Compare to numbers entered by the user.

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print(num1 == num2)
print(num1 > num2)
print(num1 < num2)

#Find whether two strings are equal

str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")
print(str1 == str2)
