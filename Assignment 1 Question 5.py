while True:
    mark=int(input("Enter a mark between 0 and 100: "))
    if 75<=mark<=100:
        print("Distinction!")
        break
    elif 60<=mark<=74:
        print("Credit!")
        break
    elif 50<=mark<=59:
        print("Passed!")
        break
    elif 0<=mark<=49:
        print("Fail!")
        break
    else:
        print("Error! Mark outside of range.")
