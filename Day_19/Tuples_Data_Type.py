#Tuples is an ordered, immutable sequence of objects. Items in tuple are eclosed in parantheses ()
#Seperated by comma.

#Creating tuples
# Expmty Tuples

tup = ()
data_ = tuple()

#Tuple with data

tup1 = (10, 20, 30)                 # Tuple of Integers
tup2 = (10.77, 20.89, 60.1, 33.11)  # Float tuple
tup3 = ("two", "Three", "Four")    # Tuple of strings
tup4 = (("Raunak", 87), ("Ayush", 30, 40), (70, 32, 54, 87)) #Nested Tuples
tup5 = (100, "Pratyunsh", 17.65)  #Tuple of mixed data types i.e. Heterogeneous data


#Tuple without Parentheses (Tuple Packing)
#You can create a tuple without parentheses by just separating values with commas.
#Python by default conside it as tuple

packed_tuple = 2026, "Nana Patekar", 4.88, True, 1.23E-1, 5 + 3j

print(packed_tuple)
print("Type: ", type(packed_tuple))
print("length: ", len(packed_tuple))

#Single element tuple:
#A single- element tuple requires trailing comma. Without it, python treats the value as its original data type.

single_tuple = ('5',)
print(type(single_tuple))

not_a_single_tuple = ('5')
print(type(not_a_single_tuple))

#Tuple are immutable operations like append throws exceptions

tuple_test = (2022, 2026, "Basken", "Robins", 2027)

tuple_test.insert(1, "Coffe Day")
print(tuple_test)

#slicing of tuples

birds = ("Parrot", "Pigeon", "Owl", "Eagle", "Ostrich", "Chicken", "Crow", "Birds", "Feather", "Flock", "Flight")

#Example: printing elements within a particular range:
print(birds[1::2]) #using positive indexes
print(birds[-6::8])  #using negative indexes

#Example from particular index to end
print(birds[2::])
print(birds[-4::])

#Example from start to a given index
print(birds[: 6])
print(birds[::-4])

#Example print with steps/ Skips
print(birds[::3])
print(birds[-4:4:-2)

#Access particular elements
birds1 = ("Parrot", "Pigeon", "Owl", "Eagle", "Ostrich", "Chicken", "Crow", "Birds", "Feather", "Flock", "Flight")
print(birds1[3])


#Immutabillity of tuples

birds2 = ("Parrot", "Pigeon", "Owl", "Eagle", "Ostrich", "Chicken", "Crow", "Birds", "Feather", "Flock", "Flight")

del birds2[3]
print(birds2)

birds3 = ("Parrot", "Pigeon", "Owl", "Eagle", "Ostrich", "Chicken", "Crow", "Birds", "Feather", "Flock", "Flight")
del birds3
print(birds3)

birds4 = ("Parrot", "Pigeon", "Owl", "Eagle", "Ostrich", "Chicken", "Crow", "Birds", "Feather", "Flock", "Flight")

#All methods that can be performed on a data type
print(dir(tuple))

#To modify a tuple first convert it to a list first.

my_tuple = ("Parrot", "Pigeon", "Owl", "Eagle", "Ostrich", "Chicken", "Crow", "Birds", "Feather", "Flock", "Flight")
my_list = list(my_tuple)
my_list[1] = "Beacon"
my_tuple = tuple(my_list)
print(my_tuple)


for ele in my_tuple:
    print(ele, end = " ")