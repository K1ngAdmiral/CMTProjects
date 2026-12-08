students = []

while True:
    print("\n--- Student Registration System ---")
    print("a. Register student")
    print("b. Display students")
    print("c. Check total students")
    menu = input("Pick a menu option: ")

    if menu == "a":
        name = input("Enter new student name: ")
        students.append(name)
        print(name, "has been registered.")
    elif menu == "b":
        print("Registered students:")
        for student in students:
            print(student)
    elif menu == "c":
        print("Total registered students:", len(students))
    else:
        print("Invalid option. Please choose a, b or c.")