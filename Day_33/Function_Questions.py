#Create seperate function for booking ticket, cancelling
# ticket and checking PNR status
import time

pnr_record = []
available_slots = ["A) 10:55", "B) 11.30 ", "C) 11.45", "D) 12:30"]
def booking_tkt(person_info: list[str], slot) -> int:
    name = person_info[0]
    age = person_info[1]
    mobile_no = person_info[2]
    seat_no = person_info[3]
    print("Checking slots")
    time.sleep(2)
    print(f"Ticket Confirmed for slot {slot} Passenger_name: {name} Age {age} Mobile Number: {mobile_no}")
    pnr = age + mobile_no + seat_no
    pnr_record.append(pnr)
    print(f"PNR Number: {pnr}")

def cancel_tkt(pnr):
    print("Ticket Cancelling")
    if pnr in pnr_record:
        pnr_record.remove(pnr)
    time.sleep(2)
    print(f"Ticket Cancelled")

def check_tkt(pnr):
    print("Checking PNR status")
    time.sleep(2)
    if pnr in pnr_record:
        print("Ticket Confirmed for PNR: ", pnr)
    else:
        print("Ticket waiting confirmation")

while True:

    print("What would you like to do? ")
    print("1. Book Ticket", "2. Cancel Ticket", "3. Check Ticket, 4. Exit")
    user_input = input("Please select an option: ")
    if user_input == "1":
        person_info = []
        person_info.append(input("Please enter your name: "))
        person_info.append(input("Please enter your age: "))
        person_info.append(input("Please enter your mobile number: "))
        person_info.append(input("Please enter your seat number: "))
        print(available_slots)
        slot = input("Please select a slot: ")
        booking_tkt(person_info, slot)
    elif user_input == "2":
        pnr = int(input("Enter your PNR Number: "))
        cancel_tkt(pnr)
    elif user_input == "3":
        pnr = int(input("Enter your PNR Number: "))
        check_tkt(pnr)
    elif user_input == "4":
        print("Exiting Application")
        time.sleep(1)
        break
    else:
        print("Invalid Input! Enter option 1 to 4")



