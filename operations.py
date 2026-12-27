def add_student(student_list, student_id, student_name, student_marks):
    for student in student_list:
        if student["id"] == student_id:
            return "Student Already Exists"
    student_list.append({"id" : student_id, "name" : student_name, "marks" : student_marks})
    return "Student Add Successfully"
def search_student(student_id,student_list):
    for student in student_list:
        if student["id"] == student_id:
            return student
    return "Student Not Found"
def update_marks(student_list,student_id,new_marks):
    for student in student_list:
        if student["id"] == student_id:
            student["marks"] = new_marks
            return "Marks Updated"
    return "Student Not Found"
def delete_student(student_id,student_list):
    for student in student_list:
        if student["id"] == student_id:
            student_list.remove(student)
            return "Student Deleted Successfully"
    return "Student Not Found"
def display_students(student_list):
    for student in student_list:
        print(student)