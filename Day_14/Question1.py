#Ask the user for a positive number and print a countdown
#from that nuber to 1, followed by "Times Up!"
import time
user_input = int(input("Enter the number for countdown: "))
while user_input:
    print(user_input)
    user_input -= 1
    time.sleep(1)