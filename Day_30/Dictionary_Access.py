#acess elements of dictionary

capitals = {"Maharashtra" : "Mumbai",
            "Gujrat" : "Gandhinagar",
            "Telengana" : "Hyderabad",
            "West Bengal" : "Kotal"}

#Acess item using key

print("Capital of Telengana is: ", capitals["Telengana"])
print("Capital of Gujrat is: ", capitals["Gujrat"])


#using get() operator

print("Capital of Maharashtra is: ", capitals.get("Maharashtra"))
print("Capital of West Bengal is: ", capitals.get("West Bengal"))

#Access error if key not found
#print(capitals["Delhi"])
# to solve this use get()

print("Capital of Haryana:", capitals.get("Haryana", "Haryana not in keys"))


#Loop through dictionary
capitals = {"Maharashtra" : "Mumbai", "Gujrat" : "Gandhinagar", "Telengana" : "Hyderabad"
            , "West Bengal" : "Kotal"}
for k in capitals:
    print(k.upper(), ":", capitals[k].upper()) #k.upper for keys and [k].upper of values
