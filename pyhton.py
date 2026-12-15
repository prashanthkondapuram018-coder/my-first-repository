# displaying student information
print("STUDENT INFORMATION")
print("-----*********-----")
student_name = "prashanth"
student_age = 21
student_marks = 64.5
is_passed = True

# list of subjects

student_subjects = ["python", "sql", "c++", "java"]

# displaying student information in dictionary format

student_info = {
    "name": student_name,
    "age": student_age,
    "marks": student_marks,
    "is_passed": is_passed,
    "subjects": student_subjects
}

print("name:", student_name)
print("age:", student_age)
print("marks:", student_marks)
print("is_passed:", is_passed)
print("subjects:", student_subjects)

print("\nDisplaying student information in dictionary format")
print(student_info)


print("\nData types of student information")
print("name:", type(student_name))
print("age:", type(student_age))
print("marks:", type(student_marks))
print("is_passed:", type(is_passed))
print("subjects:", type(student_subjects))
print("student_info:", type(student_info))
