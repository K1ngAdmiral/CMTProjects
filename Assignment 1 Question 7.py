import math

while True:
    num=int(input("Enter a positive integer greater than 1: "))

    if num<=1:
        print("Not a prime number.")
    else:
        for i in range(2, math.isqrt(num)+1):
            if num%i==0:
                print(f"{num} is not a prime number.")
                break
        else:
            print(f"{num} is a prime number.")
            break

