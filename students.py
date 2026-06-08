students = []

def add_student():
    name = input("Enter student name: ")
    students.append(name)
    print("Student added successfully!\n")

def view_students():
    if len(students) == 0:
        print("No students found.\n")
    else:
        print("\nStudent List:")
        for i, student in enumerate(students, start=1):
            print(f"{i}. {student}")
        print()

def delete_student():
    view_students()
    if len(students) > 0:
        try:
            num = int(input("Enter student number to delete: "))
            removed = students.pop(num - 1)
            print(f"{removed} deleted successfully!\n")
        except:
            print("Invalid choice!\n")

while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!\n")