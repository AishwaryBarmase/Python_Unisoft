# # A list contains numbers from 1 to 10:
# # but some numbers are missing.
# # find the missing numbers.
#
# Method 1
# numbers = [1, 2, 4, 6, 7, 9, 10]
# missing_nums = []
# for i in range(11):
#     if i not in numbers:
#         missing_nums.append(i)
# print("Missing Numbers are: ",missing_nums)
#
#  Method 2
# new = [i for i in range(11) if i not in numbers]
# print(new)
#
# Method 3
numbers = [1, 2, 4, 6, 7, 9, 10]

for i in range(11):
    if i not in numbers:
        print(i, end = " ")