# Create your data storage
students = {}
courses = {}
enrollments = {}
marks = {}
fees = {}

# Student Registration (Question 1)
def add_student():
    student_id = input("Enter student ID: ")

    if student_id in students:
        print("Student already exists!")
        return

    name = input("Enter name: ")
    age = input("Enter age: ")

    students[student_id] = {
        "name": name,
        "age": age
    }

    print("Student added successfully!")

# display students: 
def view_students():
    if not students:
        print("No students found.")
        return

    for sid, info in students.items():
        print(f"ID: {sid}, Name: {info['name']}, Age: {info['age']}")


# Course Management (Question 2)
def add_course():
    course_id = input("Enter course ID: ")

    if course_id in courses:
        print("Course already exists!")
        return

    name = input("Enter course name: ")

    courses[course_id] = name
    print("Course added!") 

# View courses:
def view_courses():
    if not courses:
        print("No courses available.")
        return

    for cid, name in courses.items():
        print(f"{cid}: {name}") 

# Delete course:
def delete_course():
    course_id = input("Enter course ID to delete: ")

    if course_id in courses:
        del courses[course_id]
        print("Course deleted.")
    else:
        print("Course not found.")

# Enrollment Management (Question 3)
def enroll_student():
    student_id = input("Enter student ID: ")
    course_id = input("Enter course ID: ")

    if student_id not in students:
        print("Student does not exist.")
        return

    if course_id not in courses:
        print("Course does not exist.")
        return

    if student_id not in enrollments:
        enrollments[student_id] = []

    if course_id in enrollments[student_id]:
        print("Already enrolled.")
        return

    if len(enrollments[student_id]) >= 6:
        print("Max 6 courses allowed.")
        return

    enrollments[student_id].append(course_id)
    print("Enrollment successful!")

# Marks Management (Question 4)
def add_marks():
    student_id = input("Enter student ID: ")
    course_id = input("Enter course ID: ")

    if student_id not in enrollments or course_id not in enrollments[student_id]:
        print("Student not enrolled in this course.")
        return

    mark = int(input("Enter mark: "))

    if student_id not in marks:
        marks[student_id] = {}

    marks[student_id][course_id] = mark

    print("Mark added!")

# Grade function:
def get_grade(mark):
    if mark >= 75:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "Fail"
    
# Fee Management (Question 5)
def pay_fees():
    student_id = input("Enter student ID: ")
    amount = float(input("Enter amount to pay: "))

    total_fee = 10000  # example

    if student_id not in fees:
        fees[student_id] = 0

    if fees[student_id] + amount > total_fee:
        print("Overpayment not allowed!")
        return

    fees[student_id] += amount

    balance = total_fee - fees[student_id]

    print(f"Payment successful. Balance: {balance}")