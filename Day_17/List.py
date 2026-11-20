#Finding Index of a Value

#Use .index(value) to get the position of first occurrence.

nums = [10, 20, 30, 40, 50]
print(nums.index(40))
print(nums[3])


#Enumerate function in Python
#Get index and value togther

fruits = ["apple", "banana", "cherry", "orange", "strawberry","Sweetmelon"]
print(fruits)

for idx, val in enumerate(fruits):
    print(idx, val)

#Slicing operations on List

lst = ["apple", "banana", "cherry", "orange", "strawberry","Sweetmelon"]

print(lst[0:4])   # Elements from start to 3
print(lst[2:])    # Elements from 2 to end
print(lst[-1::-1])  #Elemetents from last to first
print(lst[0:5:2])   #Elements from start to end but skip of 1


#List Methods
list_elements = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list_elements)

#Extend
#add multiples elements or join to list
list_elements.extend([11])
print(list_elements)

#word_list.extend(["Prefacture", "Residence"])
word_list = ["City","Town", "Park", "Apartment"]
print(word_list)
word_list.insert(2, "Korea")
print(word_list)

#Clear all elements and return empty list
word_list2 = word_list.copy()

word_list2.clear()
print(word_list)

#count()
#Return how many times an element apperas
duplicate_values = [1, 2, 5, 5, 3, 8, 9, 11, 10, 3, 8, 0, 1, 4, 8]
print(duplicate_values.count(5))

#sort()
new_duplicate = duplicate_values.sort()
print(new_duplicate)


#sort(reverse=True)
rev_duplicate = duplicate_values.sort(reverse=True)
print(rev_duplicate)

#reverse()
print(duplicate_values.reverse())

#copy()
new2_duplicate = duplicate_values.copy()
print(new2_duplicate)