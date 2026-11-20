#Strings in python is sequence of character enclosed in '___' or "___" or '''_____'''

str1 = 'Hello'
str2 = "Worlds"
str3 = '''This is a multi line 
string for strings chapter'''

print(str1)
print(str2)
print(str3)

print("\n")
#Concatenation
a = "Hello "
b = "World"
print(a + b)

#Repetaiton (To repeat same string
print("\n")
print(a * 5)

#Indexing
# Example
#    -9 -8 -7  -6  -5   -4   -3   -2    -1
#str = e  d  u   c   a    t    i    o     n
#     0  1  2   3   4    5    6    7     8

#str[4] = a  # equivalent to str[-5]
#str[-6] = c # equivalent to str[4]

#Slicing (Extract Part of string)
# Start : End : Step
#  0    : 5   =  educa
#  1    :  8 = ducati0
#       :  5  = educa
# 2     :      =  ucation
# blank by deafult start or end at 0
# 2 :   : 2  =  uain

slc_str = 'Hello World'
print(slc_str[2:])
print(slc_str[:8])
print(slc_str[::2])

#String Methods

str_meth = "Hello world"
print(str_meth.upper()) #HELLO WORLD
print(str_meth.lower()) # hello world
print(str_meth.capitalize()) # Hello World
print(str_meth.replace("World", "Aishwary"))
print(str_meth.replace("Hello", "Hi"))
print(str_meth.split()) #['Hello', 'World']
print("Python".startswith("Py"))  #True
print("Python".endswith("on"))    #True
print(str_meth.strip())  #Helloworld


#String Searching
txt = '''Python Programming language
is a high level programming language'''
print("high" in txt)  # True
print("java" not in txt) # True
print("Python" not in txt) # False

