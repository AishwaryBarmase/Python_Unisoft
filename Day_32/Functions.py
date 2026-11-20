#A function is a named block of code that performs a specific task.
# It is written once and can be used(Called) multiple times in a program.

#Code reusability
#Reducing repetation

#Creating a funciton

#Function without parameters

def add():
    x = 10
    y = 20
    z = x + y
    print(z)

add()

#Function with parameters
def new_add(x, y):
    z = x + y
    print(z)

new_add(30, 80)  #Values passed in Functions are called arguments

def multi(a, b):
    return a * b
print(multi(4, 5))

# Example

def square(x):
    return x * x

result = square(5)
print(result)

#Function without parameters or arguments but return value

def cube():
    n = int(input("Enter number to find cube: "))
    return n * n * n
result = cube()
print(result)
print(cube())

#Function with default paramters

def city(name= "Candigarh"):
    return name

print(city("Nagpur"))
print(city())

def percent(python, sql, excel=88, tableau = 89):
    max_marks = int(input("Total marks: "))
    val = (python + sql + excel + tableau) * 100 / max_marks
    return val

print(percent(80, 90, 85, 94))
print(percent(80, 89))