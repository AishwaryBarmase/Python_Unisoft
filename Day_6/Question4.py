#A User can login if the username is correct and passeord is correct
Username = "Kalki"
Password = "Avatar"
Enter_Username = input("Enter Your Username: ")
Enter_Password = input("Enter Your Password: ")

print("Login: ")
print(Enter_Username == Username and Enter_Password == Password)
