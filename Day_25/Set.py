#Set {}
#Collection of Unordered unique elements

my_set = {1,2,4,6,1,4,2,7,9}
print(len(my_set))
print(my_set)

str_set = {"Mumbai", "Goa", "Bangalore", "Chennai", "Mumbai", "Bangalore", "Chandigarh"}
print(len(str_set))
print(str_set)

my_set1 = {1.1,2.9,4.4,6.1,1.7,4.2,2.5,7.8,9.8}
print(my_set1)

my_set2 = {"Hello", 9.12, 3, True}
print(my_set2)

my_set3 = {3, (5,3,6), True, (1,3,6,4)}   #Mix data type
print(my_set3)
#Set allow immutable data types

#my_set4 = {10.33, "Core", ["Ipad","Iphone", "Ipod", "IMac", "Earpods"]}
#Set doesn't allow mutable data types like list.

#Loop Through a Set
my_set= {"one", "two", "three", "four", "five", "six", "seven", "eight"}

for i in my_set:
    print(i.upper())

print(list(enumerate(my_set)))
print("Index : Value")

for i, v in enumerate(my_set):
    #print(i, '    :', v.capitalize())
    print(i, '    :', v.title())