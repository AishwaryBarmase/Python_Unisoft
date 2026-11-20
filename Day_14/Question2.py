# Store a secret number in a varibale.
# Keep asking the user to guess until they guess correctly. Display "Too High"
# or "Too Low: after each incorrect guess
secret = 28
user_input = 0
while secret != user_input:
    user_input = int(input("Enter number between 1 to 30: "))
    if 30 < user_input < 0:
        print("Enter in given range 1  to 30")
    elif user_input < secret:
        print("Too Low")
    elif user_input > secret:
        print("Too High")
print("Guess Correct: ", secret)


