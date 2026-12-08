while True:
    n1=int(input("Enter the First Number: "))
    op=input("Select an operator: +, -, *, /, **: ")
    n2=int(input("Enter the Second Number: "))

    if op=="+":
        print(f"{n1} + {n2} = {n1+n2}")
    
    elif op=="-":
        print(f"{n1} - {n2} = {n1-n2}")

    elif op=="*":
        print(f"{n1} * {n2} = {n1*n2}")

    elif op=="/":
        print(f"{n1} / {n2} = {n1/n2}")

    elif op=="**":
            print(f"{n1} ** {n2} = {n1**n2}")
    else:
        print(f"{op} is not a valid operator")
