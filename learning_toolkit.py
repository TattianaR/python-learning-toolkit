print()
print("=" * 40)
print("MY LEARNING TOOLKIT")
print("=" * 40)
print()

profile = ["variables", "loops", "lists"]
skills = ["Python", "GitHub", "HTML", "CSS", "AI"]
learning_goal = "Python proficient"

def view_menu():
    print("1. View my profile")
    print("2. View my skills")
    print("3. Add a skill")
    print("4. View learning goal")
    print("5. Exit")

def view_profile():
    print("View my profile: ", profile)

def view_skills():
    print("View my skills: ", skills)

def add_skill():
    new_skill = input("Add a skill: ").strip()

    if not new_skill:
        print("You did not enter a skill.")
        return

    duplicate_found = False

    for skill in skills:
       if skill.lower() == new_skill.lower():
          duplicate_found = True

          break

    if not duplicate_found:
        skills.append(new_skill)
        print("Skill added: ", skills)

    else:
        print(f"Skill '{new_skill}' is already in the list.")

def view_learning_goal():
    print("View my learning goal: ", learning_goal)

while True:
    view_menu()
    try:
        choice = int(input("Please choose an option (1-5): "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        continue

    if choice == 1:
        view_profile()
    elif choice == 2:
        view_skills()
    elif choice == 3:
        add_skill()
    elif choice == 4:
        view_learning_goal()
    elif choice == 5:
        print("Exit")
        break

    else:
        print("Please choose an option between 1 and 5.")


#break → leaves the loop
#return → leaves the function
