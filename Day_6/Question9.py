#A vehicle can start if the key is detected and the security system is not active

Key_detection = input("Do you have access to your key (Yes / No): ")
Security_system = input("security system Status (On / Off): ")

print((Key_detection == "Yes" and Security_system == "Off") and "Car can start" or "Car cannot start")