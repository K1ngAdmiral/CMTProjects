print("###############################")
print("CMT GUESSING GAME")
print("###############################")
print()

data_base_questions={"What is 4+ 4": "8",
                    "What is a noun": "Naming word",
                    "What is Gauteng":"A province in south africa",
                    "What is Python?": "A programming language",
                    "What does HTML stand for?": "HyperText Markup Language"}

correct_answers=0
incorrect_answers=0
total_questions=len(data_base_questions)

for question, answer in data_base_questions.items():
    user=input(f"{question}: ")
    if user==answer:
        print("Correct!")
        correct_answers+=1
    else:
        print("Incorrect!")
        incorrect_answers+=1
print()

print("###############################")
print("Total Score")
print("###############################")
print()

print(f"Total number of questions : {total_questions}")
print(f"Wrong answers : {incorrect_answers}")
print(f"Correct answers : {correct_answers}")
print(f"Percentage obtained : {round(correct_answers/ total_questions * 100)}")
