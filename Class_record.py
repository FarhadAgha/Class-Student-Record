# -------------------------------
# Smart Student Record Manager
# -------------------------------

students = {}

def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks
    print("✅ Student added successfully!\n")

def view_students():
    if not students:
        print("⚠ No student records found.\n")
        return
    
    print("\n📋 Student Records:")
    for name, marks in students.items():
        print(f"{name} → {marks}")
    print()

def find_topper():
    if not students:
        print("⚠ No data available.\n")
        return
    
    topper = max(students, key=students.get)
    print(f"🏆 Topper: {topper} with {students[topper]} marks\n")

def class_average():
    if not students:
        print("⚠ No data available.\n")
        return
    
    avg = sum(students.values()) / len(students)
    print(f"📊 Class Average: {round(avg,2)}\n")

# -------------------------------
# Main Menu
# -------------------------------

while True:
    print("====== Student Record Manager ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Find Topper")
    print("4. Class Average")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        find_topper()
    elif choice == "4":
        class_average()
    elif choice == "5":
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid choice\n")