positive=[]
negative=[]


while True:
    num=int(input("Please enter an Integer: "))
    if num>0:
        positive.append(num)    
    elif num<0:
        negative.append(num)
    else:
        print(sum(positive))
        break