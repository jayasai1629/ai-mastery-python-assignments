student_name = "Anu"
student_age = 21
course_fee = 1500.0
is_enrolled = True
practice_score = 0
completed_lessons = 4
print("student_name:", student_name, "Type:", type(student_name))
print("student_age:", student_age, "Type:", type(student_age))
print("course_fee:", course_fee, "Type:", type(course_fee))
print("is_enrolled:", is_enrolled, "Type:", type(is_enrolled))
print("practice_score:", practice_score, "Type:", type(practice_score))
print("completed_lessons:", completed_lessons, "Type:", type(completed_lessons))

# Invalid: 2name - starts with number
# Invalid: student name - contains space

print("Old score:", practice_score)
practice_score = practice_score + 10
practice_score = practice_score + 5
print("New score:", practice_score)
is_enrolled = False
print("Enrolled:", is_enrolled)

student_count = 2
course_fee = 1500.0
discount = 500
total_fee = student_count * course_fee
final_fee = total_fee - discount
average_fee = final_fee / student_count
print("Total Fee:", total_fee)
print("Final Fee:", final_fee)
print("Average Fee:", average_fee)

print("10 / 3:", 10 / 3)
print("10 // 3:", 10 // 3)
print("5 ** 2:", 5 ** 2)
print("type(10 / 2):", type(10 / 2))
print("type(10 // 2):", type(10 // 2))