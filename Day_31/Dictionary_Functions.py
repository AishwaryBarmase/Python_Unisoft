#Copy dictionary

#Shallow Copy

Player_Name = {1 : "Player 1", 2 : "Player 2", 3 : "Player 3"}

Player_Health = Player_Name

print(id(Player_Health))
print(id(Player_Name))

#Deep Copy
Player_Level = Player_Name.copy()
print(Player_Level)
print(id(Player_Level))

#Dictioinary Membership

#Search by key

print(1 in Player_Level)      #Search by key
print(4 not in Player_Level)  # Search by key
print("Player 1" in Player_Level)

#Search by values()
print("Player 1" in Player_Level.values())
print("Player 3" in Player_Level.values())

#Search by key and value
print((1, "Player 3") in Player_Level.items())

#all() and any()

#all() return True if all values are 1 or True

#any() return False if all values are False

#Dictionary Compreshension

#Standard method
info = {}

for x,y in [["Name", "Bikas"], ["age", 27]]:
    info[x] = y

print(info)

#Dictionary Compreshension

info = {x:y for x,y in [["Name", "Bikas"], ["age", 27]]}
print(info)



