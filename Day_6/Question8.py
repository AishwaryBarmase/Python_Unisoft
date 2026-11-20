email = input("Do you have access to your email (Yes / No): ")
phone = input("Do you have access to your phone (Yes / No): ")

print((email == "Yes" or phone == "Yes") and "User can reset their password" or "User cannot reset their password")