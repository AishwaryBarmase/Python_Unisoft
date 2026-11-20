# Two seprate departments maintain seprate employee lists.
# Find the employees who apperr in both lists.
#

department_a = ["Amit", "Priya", "Rahul", "Neha"]
department_b = ["Neha", "Amit", "Karen", "Pooja"]

for i in department_a:
    for j in department_b:
        if i == j:
            print("Common Employees: ", i)