while True:
    num=int(input("Enter a number: "))

    if num%2==0:
        print(f"The number {num} is Even.")
    else:
        print(f"The number {num}  is Odd.")


    n1=int(input("Enter the First Number: "))
    n2=int(input("Enter the Second Number: "))

    if n1<n2:
        print(f"{n1} is less than {n2}")
    elif n1>n2:
        print(f"{n1} is greater than {n2}")
    else:
        print(f"{n1} is equal to {n2}")



