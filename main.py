
from storage import (
    initialize_database,
    add_student,
    search_student,
    update_marks,
    delete_student,
    display_students,
    is_valid_student_id
)


# Initialize SQLite database
initialize_database()


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Display Students")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid Input")
        continue

    # ADD STUDENT
    if choice == 1:
        try:
            student_name = input("Enter Student Name: ").strip()

            if not student_name.replace(" ", "").isalpha():
                print("Please Enter Valid Name")
                continue

            student_id = input("Enter Student ID: ").strip().upper()

            if not student_id:
                print("Student ID cannot be empty")
                continue

            if not is_valid_student_id(student_id):
                print("Invalid Student ID format (example: 23X51A0590)")
                continue

            student_marks = int(input("Enter Student Marks: "))

            if student_marks < 0 or student_marks > 100:
                print("Marks must be in 0 - 100")
                continue

            result = add_student(
                student_id,
                student_name,
                student_marks
            )

            print(result)

        except ValueError:
            print("Invalid Input")
            continue

    # SEARCH STUDENT
    elif choice == 2:
        student_id = input("Enter Student ID: ").strip().upper()

        if not student_id:
            print("Student ID cannot be empty")
            continue

        if not is_valid_student_id(student_id):
            print("Invalid Student ID format (example: 23X51A0590)")
            continue

        student = search_student(student_id)

        if student is None:
            print("Student Not Found")
        else:
            print(f"ID: {student[0]}")
            print(f"Name: {student[1]}")
            print(f"Marks: {student[2]}")

    # UPDATE MARKS
    elif choice == 3:
        student_id = input("Enter Student ID: ").strip().upper()

        if not student_id:
            print("Student ID cannot be empty")
            continue

        if not is_valid_student_id(student_id):
            print("Invalid Student ID format (example: 23X51A0590)")
            continue

        try:
            new_marks = int(input("Enter New Marks: "))

            if new_marks < 0 or new_marks > 100:
                print("Marks must be in 0 - 100")
                continue

            result = update_marks(student_id, new_marks)

            if result:
                print("Marks Updated")
            else:
                print("Student Not Found")

        except ValueError:
            print("Invalid Input")
            continue

    # DELETE STUDENT
    elif choice == 4:
        student_id = input("Enter Student ID: ").strip().upper()

        if not student_id:
            print("Student ID cannot be empty")
            continue

        if not is_valid_student_id(student_id):
            print("Invalid Student ID format (example: 23X51A0590)")
            continue

        result = delete_student(student_id)

        if result:
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")

    # DISPLAY ALL STUDENTS
    elif choice == 5:
        students = display_students()

        if not students:
            print("No student records found.")
        else:
            print("\n===== STUDENT RECORDS =====")

            for student in students:
                print(
                    f"ID: {student[0]} | "
                    f"Name: {student[1]} | "
                    f"Marks: {student[2]}"
                )

    # EXIT
    elif choice == 6:
        print("Exiting......")
        print("Program Ended")
        break

    else:
        print("Choose 1-6 only")
