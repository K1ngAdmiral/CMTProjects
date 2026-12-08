participants = []
person = int(input("How many people are expected?: "))
for i in range(person):
    names=input("Enter a name: ")
    participants.append(names)
print(participants)

conference = {"Event":"CMT Technology Conference","Location":"Johannesburg","Participants":participants}

print("Conference Information")
for key, value in conference.items():
    print(key, ":", value)
print("Total number of participants:", len(participants))

print("Participant list:")
for name in participants:
    print(name)