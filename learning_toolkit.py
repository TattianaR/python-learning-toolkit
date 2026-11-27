print()
print("=" * 40)
print("MY LEARNING TOOLKIT")
print("=" * 40)
print()

print("View my profile")
print("View my skills")
print("Add a skill")
print("View learning goal")
print("Exit")
print()

#Choose:

profile = ["variables", "loops", "lists"]

skills = ["Python", "GitHub", "HTML", "CSS", "AI"]

learning_goal = "Python proficient"

print()

user_choice = ""

while user_choice != "5":
    user_choice = input("Choose: ")
    if user_choice == "1":
     print("View my profile: ", profile)
    elif user_choice == "2":
     print("View my skills: ", skills)
    elif user_choice == "3":
     skills.append(input("Add a skill: "))
     print("Skill added: ", skills)
    elif user_choice == "4":
     print("View learning goal: ", learning_goal)
    elif user_choice == "5":
     print("Exit")
    else:
     print("Invalid choice. Please choose 1-5")

