#Loops
#Print Multiplication table of 7

for _ in range(1, 11):
    print(7 * _)

#Ask the user to enter the salaries of 5 employees one by one
#Use a for loop to total the salary
#Find the average salary
total_salary = 0
for i in range(1, 6):
    salary = float(input("Enter salary for employee: "))
    total_salary += salary
print("Total Salary: ",round(total_salary), "Average Salary: ", round(total_salary/5))

#Askt the user to enter the price of 5 products one by one
#Calculate the total bill using a for loop
#Count how many items cost more than Rs. 1000.

total_bill = 0
count = 0
for i in range(1, 6):
    item_price = float(input("Enter item price: "))
    total_bill += item_price
    if 1000 <= item_price:
        count +=1
print(f"Total bill for Customer: {total_bill} and count of items that are more than Rs.1000: {count} ")


#Starting balance = Rs.10,000
#Ask the user to enter 5 transactions.
#Positive -> deposit
#Negative - withdrawal
#use a for loop to calculate the final balance

total_balance = 10000
for i in range(1, 6):
    trans = float(input("Enter transaction amount: "))
    total_balance += trans
print("Final balance after 5 transaction: ", total_balance)