students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll_no = input("Enter Roll Number: ")
        name = input("Enter Name: ")

        student = {
            "Roll No": roll_no,
            "Name": name
        }

        students.append(student)
        print("Student Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            print("\nStudent List:")
            for student in students:
                print("Roll No:", student["Roll No"])
                print("Name:", student["Name"])
                print("----------------")

    elif choice == "3":
        roll_no = input("Enter Roll Number to Search: ")
        found = False

        for student in students:
            if student["Roll No"] == roll_no:
                print("Student Found")
                print("Roll No:", student["Roll No"])
                print("Name:", student["Name"])
                found = True

        if not found:
            print("Student Not Found")

    elif choice == "4":
        roll_no = input("Enter Roll Number to Delete: ")

        for student in students:
            if student["Roll No"] == roll_no:
                students.remove(student)
                print("Student Deleted Successfully!")
                break
        else:
            print("Student Not Found")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")