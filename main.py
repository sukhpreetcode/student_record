# student_management.py

import os

FILENAME = "students.txt"

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    clas = input("Enter Class: ")
    
    with open(FILENAME, "a") as f:
        f.write(f"{roll},{name},{age},{clas}\n")
    print("✅ Student added successfully!\n")


def view_students():
    if not os.path.exists(FILENAME):
        print("❌ No records found!\n")
        return
    
    with open(FILENAME, "r") as f:
        print("\n--- Student Records ---")
        for line in f:
            roll, name, age, clas = line.strip().split(",")
            print(f"Roll: {roll}, Name: {name}, Age: {age}, Class: {clas}")
        print()


def search_student():
    if not os.path.exists(FILENAME):
        print("❌ No records found!\n")
        return

    print("Search by:")
    print("1. Roll Number")
    print("2. Name")
    choice = input("Enter your choice (1 or 2): ")

    found = False

    with open(FILENAME, "r") as f:
        if choice == "1":
            roll_search = input("Enter Roll No to Search: ")
            for line in f:
                roll, name, age, clas = line.strip().split(",")
                if roll == roll_search:
                    print(f"\n✅ Student Found:")
                    print(f"Roll: {roll}, Name: {name}, Age: {age}, Class: {clas}\n")
                    found = True
                    break

        elif choice == "2":
            name_search = input("Enter Name to Search: ").strip().lower()
            for line in f:
                roll, name, age, clas = line.strip().split(",")
                if name.lower() == name_search:
                    print(f"\n✅ Student Found:")
                    print(f"Roll: {roll}, Name: {name}, Age: {age}, Class: {clas}\n")
                    found = True

        else:
            print("❌ Invalid choice!\n")
            return

    if not found:
        print("❌ Student not found!\n")


def update_student():
    roll_update = input("Enter Roll No to Update: ")
    updated = False
    
    if not os.path.exists(FILENAME):
        print("❌ No records found!\n")
        return

    lines = []
    with open(FILENAME, "r") as f:
        lines = f.readlines()

    with open(FILENAME, "w") as f:
        for line in lines:
            roll, name, age, clas = line.strip().split(",")
            if roll == roll_update:
                print("Enter new details:")
                name = input("New Name: ")
                age = input("New Age: ")
                clas = input("New Class: ")
                f.write(f"{roll},{name},{age},{clas}\n")
                updated = True
            else:
                f.write(line)

    if updated:
        print("✅ Record updated successfully!\n")
    else:
        print("❌ Roll No not found!\n")


def delete_student():
    roll_delete = input("Enter Roll No to Delete: ")
    deleted = False
    
    if not os.path.exists(FILENAME):
        print("❌ No records found!\n")
        return

    lines = []
    with open(FILENAME, "r") as f:
        lines = f.readlines()

    with open(FILENAME, "w") as f:
        for line in lines:
            roll, name, age, clas = line.strip().split(",")
            if roll == roll_delete:
                deleted = True
            else:
                f.write(line)
    
    if deleted:
        print("✅ Record deleted successfully!\n")
    else:
        print("❌ Roll No not found!\n")


def main_menu():
    while True:
        print("==== Student Management System ====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        print()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")


# Run program
if __name__ == "__main__":
    main_menu()
