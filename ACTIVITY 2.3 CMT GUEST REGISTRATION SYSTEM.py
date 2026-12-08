student = {"Name":"Ty","Grade":"11","Subject":["IT", "Science"]}
print(student["Name"])
print(student["Grade"])

student["Grade"]=12
print(student)

student["Age"]=int(input("Enter a new age: "))
print(student)

student.pop("Subject")

for G,F in student.items():
  print(G,":",F)
print(student)