#Changing List Items
fruits = ["apple", "banana", "cherry"]
print(fruits)
fruits[1] = "chiku"
print(fruits)
fruits[-1] = "orange"
print(fruits)

#Adding Items in List
vegetables = ["Carrot", "Brinjal", "Potato", "Chili"]
print(vegetables)
vegetables.append("Mushroom")    #adds at last of list
print(vegetables)
vegetables.insert(1, "Spinach")  #element at 1 will shift to right
print(vegetables)
vegetables.insert(-2,"Potato")  #element at 2 will shift to right
print(vegetables)

#Remove elements
items = ["Carrot", "Brinjal", "Potato", "Chili"]
print(items)

items.remove("Chili")  #Remove by value
print(items)

items.pop(2)   #Remove by index
print(items)

del items[0]  #delete by index
print(items)

#Looping through a list
names = ["Prakash", "Chhatrapati", "Ujjwal", "Khapri", "Dosar", "Jhansi"]
print(names)

#Using for loop
for _ in names:
    print(_)

#Using while loop
#remember to increase index by 1 after each iteration
new_names = names.copy()

i = 0
while i < len(new_names):
    print(new_names[i])
    i += 1

# List Comprehensiion

#Square numbers (noraml vs comprehension)

#Normal Way
square = [ ]

for i in range(1, 6):
    square.append( i ** 2 )
print(square)

#list comprehension

squares = [i**2 for i in range( 1, 6)]
print(squares)

#Filtering with condition
#Even numbers between 1  to 10\

evens = [_ for _ in range(1, 11) if _ % 2 == 0 ]
print(evens)

#Working with string
str = " python is a programming language "
str1 = str.strip()
str_lst = [char.upper() for char in str1]
print(str_lst)






