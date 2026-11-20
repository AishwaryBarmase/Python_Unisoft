#Keyword Arguments
#used to preserve order of parameters in function

def students(name, age):
    print("Student Name:", name, " ","Student Age:", age)

students(21, "Parth")

#output = Student Name: 21 Student Age: Parth

students(age = 34, name= 'Parth')

#Example 2

def fullname(firstname, middlename, lastname):
    fullname = "{} {} {}".format(firstname, middlename, lastname)
    fullname1 = f"{firstname} {middlename} {lastname}"
    print(fullname)
    print(fullname1)

fullname(lastname = "Maheshwari", firstname = "Mohan", middlename = "Pallava")

#Abribitary Arguments *args
#used when number of parameters are unknown.

def total(*numbers):
    s = 0
    for n in numbers:
        s += n
    return s

print(total(10, 20, 30, 40, 50))
print(total(30, 40, 50, 60))
print(total(120, 130, 230, 50))

list_x = [10, 30, 50, 60]
print(total(*list_x))

def add(x, *args):
    return x + sum(args)

list_a = [30, 60, 60, 30, 10, 45]
list_b = [120, 190, 160, 155, 167]

print(add(*list_b))
print(add(*list_a, *list_b))

#Keyword Arbitary Arguments *kwargs

def info(**detials):
    for k, v in detials.items():
        print(k, ":" ,v)

info(name= "Honey Singh", age = "45", brand = "Mafia Mundeer")