positive=[]
negative=[]
zero=[]

while True:
    user=int(input("Please enter a number: "))
    if user==-1:
            print("Number Found!")
            print(len(positive))
            print(len(negative))
            print(len(zero))
            break
    elif user>0:
            print("Positive")
            positive.append(user)
    elif user<0:
            print("Negative")
            negative.append(user)
    else:
            print("Zero")
            zero.append(user)

