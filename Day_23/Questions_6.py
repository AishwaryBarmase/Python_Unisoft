# # Move Zeros to the end: In a data-processing systems, move all zeros
# #to the end while preserving the order of non - zero elements.
#
# # numbers = [0, 5, 0, 3, 8, 0, 2]
# #
# # for i in numbers:
# #     if i == 0:
# #         numbers.remove(i)
# #         numbers.append(0)
# #
# # print(numbers)
#
# numbers = [0, 5, 0, 3, 8, 0, 2]
# new_list = []
#
# for i in numbers:
#     if i != 0:
#         new_list.append(i)
#
# for i in numbers:
#     if i == 0:
#         new_list.append(i)
#
# print(new_list)
#
#


numbers = [0, 5, 0, 3, 8, 0, 2]
j= 0
for i in range(len(numbers)):
    if numbers[i] != 0:
        numbers[i], numbers[j] = numbers[j], numbers[i]
        j += 1

print(numbers)