

#Add, Remove and Change values

mydict1 = {"Name" : "Anand", "ID" :" 3211", "DOB" : "1993", "Address" : "Ujjian"}

# The [] operator (used to access value mapped to a dictionary key) is used to update
# an existing key-value pair as well as add  new pair.

#Adding item in dictionary using []
mydict1["DOB"] = 1992

#ADD new key-value pair

mydict1.update({"Percentage" : "68.7%"})
print(mydict1)

#update existing
mydict1.update({"DOB" : "11-05-1990"})
print(mydict1)

#adding element

mydict1["Job"] = "Data Analyst Trainer"
print(mydict1)

#remove items

#pop() : The pop() method removes the key-value pair whose key is passed as parameter
#popitem(): The popitem() method removes the last key-value pair form dictionary
#clear(): The clear() method removes all elements from dictionary #empty dictionary
#del: We can also use del keyword to remove a dictionary item

mydict1.pop("DOB")
print(mydict1)

mydict1.popitem()
print(mydict1)

del mydict1["Name"]
print(mydict1)

mydict1.clear()
print(mydict1)

del mydict1
print(mydict1)