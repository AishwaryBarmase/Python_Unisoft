#  add() method

new_set = {'Parraot', "Pigeon", "Peacock", "Rooster", "Crow", "Hawk", "Eagle"}

print(new_set)

new_set.add("Hen")
print(new_set)

#update() method

lang_set = {"C", "Python", "Java", "Pearl", "Ruby", "Golang"}
print(lang_set)
lang_set2 = {"PHP", "JavaScript", "HTML", "C#", "Java", "Ruby"}
lang_set.update(lang_set)
#lang_set.update({"PHP", "JavaScript", "HTML", "C#", "Java", "Ruby"})
print(lang_set)
print(lang_set2)

#remove() method
#gives error if item is not present

cities = {"Tokyo", "Madrid", "Berlin", "Delhi", "Amsterdam"}
cities.remove("Tokyo")
print(cities)

cities.remove("punjab")

#discard() method
cities = {"Tokyo", "Madrid", "Berlin", "Delhi", "Amsterdam"}
print(cities)
cities.discard("Seoul")
print(cities)

#pop()
cities = {"Tokyo", "Madrid", "Berlin", "Delhi", "Amsterdam"}
#removes last
print(cities)
cities.pop()
print(cities)

#clear()
cities = {"Tokyo", "Madrid", "Berlin", "Delhi", "Amsterdam"}
cities.clear()
print(cities)
#return empty set

#del
cities = {"Tokyo", "Madrid", "Berlin", "Delhi", "Amsterdam"}
print(cities)
del cities
print(cities)

#copy() set

num_set = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}
print(num_set)

num_set2 = num_set  #gives reference to same memory object
print("Memory adress of num_set: ", id(num_set))
print("Memory adress of num_set2: ", id(num_set2))

num_set3 = num_set.copy() #creates a copy of the set
print(num_set3)
print("Memory adress of num_set: ", id(num_set))
print("Memory adress of num_set3: ", id(num_set3))


cities = {"Tokyo", "Madrid", "Berlin", "Delhi", "Amsterdam"}
cities_set = cities

cities_set.add()




