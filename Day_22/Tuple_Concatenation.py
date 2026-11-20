#To join 2 tuples
countries1 = ("Europe", "America", "Japan","China", "England")
countries2 = ("Jamecia", "Perisa", "Iran", "Iraq", "Saudi", "Malaysia")

print(countries1 + countries2)

#To print multiple times

print(countries1 * 3)


#Reverse Tuples
days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

print(days)
print(days[::-1])
rev_days = days[::-1]
print(rev_days)

#using reveresed
days2 = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
# r_days2 = reversed(days)
# print(r_days2)
# print(type(r_days2))
# print(r_days2)
# print(tuple(r_days2))

p_days = tuple(reversed(days2))
print(p_days)

#When you pass a tuple to sorted(), you get a list of sorted values as a result.

numbers = (2, 9, 5, 1, 6)
print(numbers)

print(sorted(numbers))
nums = sorted(numbers)
print(type(nums),nums)

nums_tup = tuple(sorted(numbers))
print(type(nums_tup),nums_tup)


#count() method

tup1 = (0, 1, 2, 3, 4, 4, 3, 7, 4, 8, 12, 76)
print(tup1.count(4))

tuple1 = (10, 20/80, 0.25, 10/40, 30, 60, 55)
print("tup1:", tuple1)
print("count of 0.25: ", tuple1.count(10/40))


#index() method
tupl2 = (1, 0, 3, 5, 6, 7, 3, 5)
print("Index of element 3: ",tupl2.index(3))

#Item in tuple
skills = ("Communication", "Python", "Django", "Flask", "Streamlit")

print("Flask" in skills)

#Not in tuple
print("java" not in skills)