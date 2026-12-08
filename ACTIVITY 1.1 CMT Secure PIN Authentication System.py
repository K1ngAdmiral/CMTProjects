pin = 2014
max_attempts = 3
min_attempts = 0 


print("CMT SECURE ACCESS SYSTEM")

while max_attempts>min_attempts:
    device_user=int(input("Enter a pin:"))
    if pin == device_user:
        print("Unlocked")
        break
    else:
        min_attempts+=1
        print("Try Again")
    
    
    if max_attempts == min_attempts:
        print("Too many attempts, please try again after 60 minutes")
        