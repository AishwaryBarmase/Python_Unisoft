#A Student can enter an exam hall if they have admit card and their fees are paid. Write a condition

Admit_Card = int(input("Do you have an admit card? (1 for Yes/0 for No): "))
Fees_Paid = int(input("Do you have an fees paid? (1 for Yes/0 for No): "))

print("Student Can Enter: ")
print(Admit_Card > 0 and  Fees_Paid > 0)