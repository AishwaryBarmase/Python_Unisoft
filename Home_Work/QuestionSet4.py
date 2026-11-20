#1. Check if "a" is present in "apple".

str1 = "apple"
for i in str1:
    if i == "a":
        print("'a' is present in the string 'apple'")


# 2. Write a program to check if a character is a vowel.
strx = "apple"
for x in strx:
    if x in "aeiouAEIOU":
        print(x, " is a vovel")
else:
    print(x, " is not a vovel")


# 3. Check if a substring "py" exists in "python".
str = "py"
str2 = "python"
if str in str2:
    print(str, "is in string")

# 4. Write a program that counts how many vowels exist in a string.
vovels = "aeiouAEIOU"
new_str = "This is a new string"
count = 0
for x in new_str:
    if x in new_str:
        count += 1
print("Number of vovels are: ", count)

#5. Validate if a word exists in a sentence.
word_check = "is"
sentence = "This is not a sentence"

if word_check in sentence:
    print("Word is in the sentence")
else:
    print("Word is not in the sentence")

