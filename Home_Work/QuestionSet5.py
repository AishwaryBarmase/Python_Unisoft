#• Write a program that checks if a variable is None.
valriable = None
if valriable is not None:
    print("Variable is not none")
else:
    print("Variable is none")
print(valriable is None)
# • Compare two integers using is.

int1 = 54
int2 = 76

print(int1 is int2)

#• Use is not to check if a variable is not None.

variable2 = None
print(variable2 is not None)

#• Compare two identical strings created dynamically using is.

str1 = input("Enter String 1")
str2 = input("Enter String 2")
print(str1 is str2)

#• Write a program that prints whether two variables refer to the same memory location.

variable_1 = 43
variable_2 = variable_1
variable_3 = 55
print(id(variable_1))
print(id(variable_2))
print(id(variable_3))