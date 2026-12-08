guest = []
person = int(input("How many people are expected?: "))
for i in range(person):
    names=input("Enter a name: ")
    guest.append(names)
print(guest)

while True:
    search=input("Search here: ")
    if search not in guest:
        print("Guest not found.")
    else:
        print("Guest found.")
        break