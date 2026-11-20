#dict() constructor
#Create dictionary with List, Tuple and Sets

d1 = dict([['a',100], ['b',{54,56,58}], ['c',101]])
print(d1)

d2 = dict(({'a', 'one'}, ('b', 'two')))
print(d2)

#Print only Keys
student = {'name':"Sona","age":23, "branch":"Computer Science"}
print(student.keys())

#print only values
print(student.values())

#print each key value pair
print(student.items())

#nested dictionary

new_dict = {1:["o","n","e"], 2:("t", "o", "w"),
            "A":{"Name":"Sanjeev", "City":"Bhardoli"},
            "B": {"Cinema", "Movie", "Film"}}
print(new_dict)

new_list = [["apple","Himachal","Shimla"], ["orange","Nagpur"],["mangoes","Madhya Pradesh"], ["banana","Kerala"]]
empty_dict = dict(new_list)
print(empty_dict)

