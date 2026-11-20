#A person can create an account if they are above 18 or have parental permission. Write Condition

Person_Age = int(input("Enter the person's age: "))
Parental_Permission = input("Parental Permission (Yes / No): ")

print("Can Person Vote: ")
print(Person_Age >= 18 or Parental_Permission == "Yes")