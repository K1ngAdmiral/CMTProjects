student_info = {}

student_info["Name"]=input("Enter a name: ")
student_info["Surname"]=input("Enter a surname: ")
student_info["Age"]=int(input("Enter your age : "))
student_info["APS"]=int(input("Enter your APS: "))
student_info["Major"]=input("Enter a major: ")

accepted=0
if student_info["Age"]<=17:
    print("You are less than 17 and is not accepted")
else:
    print("Your age is accepted")
    accepted+=1

if student_info["APS"]<=55:
    print("Your APS score is less than 55 and is not accepted")
else:
    print("Your APS score is accepted")
    accepted+=1

if student_info["Major"] in ["Arts","Music","Drama"]:
    print("We do not offer that major")
else:
    print("Your is accepted")
    accepted+=1

if accepted==3:
    print("You have been accepted by CMT University!")
else:
    print("You have been rejected by CMT University!")