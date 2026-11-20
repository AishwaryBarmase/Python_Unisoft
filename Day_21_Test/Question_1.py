# #A password is considered strong if:
# #It has at least 8 characters.
# #It contains at least one uppercase letter.
# #It contains at least one digit.
# #It does not equal "password123".
# #Task: Write conditional statements to determine
# # whether a given password meets these rules.
# # Assume the uppercase-letter and digit checks are already provided as Boolean variables.
#
# strupper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# strnum = "1234567890"
# strlen = 8
# defaultpass = "password123"
# up = 0
# num = 0
# user = input("Enter a strong password: ")
#
# if not len(user) >= strlen:
#     print("Password to short")
# elif len(user) > 16:
#     print("Password to long")
# else:
#
#     for char in user:
#         if char in strupper:
#             up +=1
#         elif char in strnum:
#             num +=1
#         else:
#             print("Password should contain a letter and a number")
#             break
# if user != defaultpass and up > 0 and num > 0:
#     print("Password is strong")
# else:
#     print("Password is weak")
#

