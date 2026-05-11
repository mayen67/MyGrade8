#ESPIRITU
#Exercise 2 (Program 1: My Class Favorites Dictionary)

class_favorites = {"Ae-shin":"AdTech", "Austin":"Math 2", "Tygre":"Social Science"}

#adding new classmate
name_add = input("Enter a name to add: ").title()
subject_add = input(f"Enter favorite subject of {name_add}: ").title()
class_favorites[name_add] = subject_add
print(f"{name_add} was added.")

#updating a subject
name_update = input("Enter a name to update: ")
if name_update in class_favorites:
    subject_update = input(f"Enter {name_update}'s new favorite subject: ").title()
    class_favorites.update({name_update : subject_update})
    class_favorites[name_update] = subject_update
    print(f"{name_update}'s favorite subject was updated to {subject_update}")

#removing a classmate
name_remove = input("Enter a name to remove: ").title()
class_favorites.pop(name_remove)
print(f"{name_remove} was removed from the list.")

#output
print("Class Favorite Subjects: ", class_favorites)
