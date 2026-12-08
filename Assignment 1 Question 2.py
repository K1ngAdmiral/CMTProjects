while True:
    num=int(input("Please enter a number between 1-10: "))
    if num>10:
        print("Error! Number is out of the range")
    else:
        for i in range(1,11):
            print(f"{num} * {i} = {num * i}")
        break