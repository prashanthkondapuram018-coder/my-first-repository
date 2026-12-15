student_name = input("Enter student name:")
marks = 78
pass_marks = 40
if marks >= pass_marks:
    result_status = "pass"
    message = "Congratulations! You have passed the exam."
elif marks == 50:
    result_status = "pass"
    message = "You have passed the exam with average marks."

else:
    result_status = "fail"
    message = " you have failed the exam."
print("Student Name:", student_name)
print("Marks:", marks)
print("Result Status:", result_status)
print("Message:", message)
#
