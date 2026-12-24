# Student & Internship Management System
from student_registration import student_registration
from internship_details import internship_registration

students = []
internships = []


while True:
    print("1. Student Registration")
    print("2. View Student Details")
    print("3. Update Student Information")
    print("4. Delete Student Records")
    print("5. Internship Program Registration")
    print("6. Attendance Management")
    print("7. Marks and Performance Management")
    print("8. Search Student by ID")
    print("0. Exit")

    choice = int(input("Enter your choice: "))


    if choice == 1:
       ID = input("Enter student ID: ")
       name = input("Enter your name: ")
       age = int(input("Enter student age: "))
       gender = input("Enter your gender: ")
       email = input("Enter your name: ")
       phone = int(input("Enter student phone number: "))
       course = input("Enter students course: ")

       student = student_registration(ID, name, age, gender, email, phone, course)

       students.append(student)
       print("student registration completed.")

    elif choice == 2:
        ID = input("Enter student ID to view:")
        print("Student details: ")
        for student in students:
            if student.ID == ID:
                print("ID: ", student.ID)
                print("Name: ", student.name)
                print("Age: ", student.age)
                print("Gender: ", student.gender)
                print("Email: ", student.email)
                print("Phone: ", student.phone)
                print("Course: ", student.course)
            else:
                print("Student not found")

        for internship in internships:
            if internship.ID == ID:
                print("Internship ID: ", internship.internship_id)
                print("Registration Date: ", internship.registration_date)
            else:
                print("No internship registered for this student")

    elif choice == 3:
        ID = input("Enter student ID to update:")
        for student in students:
            if student.ID == ID:
                student.name = input("Enter new name:")
                student.age = int(input("Enter new age:"))
                student.gender = input("Enter new gender:")
                student.email = input("Enter new email:")
                student.phone = input("Enter new phone number:")
                student.course = input("Enter new course:")
                print("Student details updated successfully")

    elif choice == 4:
        ID = input("Enter student ID for deletion:")
        for student in students:
            if student.ID == ID:
                students.remove(student)
                print("Student details are deleted")
            else:
                print("Invalid student ID")

    elif choice == 5:
        ID = input("Enter student ID:")
        internship_id = input("Enter internship ID:")
        registration_date = input("Enter registration date:")

        internship = internship_registration(ID, internship_id, registration_date)
        internships.append(internship)

        print("Internship registered successfully")

    elif choice == 6:
        ID = input("Enter student ID to mark attendance: ")
        for student in students:
            if student.ID == ID:
                attandance = input("Enter attendance: ")
                print("Attendance marked successfully in storage")

    elif choice == 7:
        ID = input("Enter student ID to add marks and performance: ")
        for student in students:
            if student.ID == ID:
                marks = input("Enter marks: ")
                performance = input("Enter performance of the student: ")
                print("Marks and Performance of the student is added successfully ")

    elif choice == 8:
        ID = input("Enter a student id: ")
        for student in students:
            if student.ID == ID:
                print("Name: ", student.name)
                print("Age: ", student.age)
                print("Gender: ", student.gender)
                print("Email: ", student.email)
                print("Phone: ", student.phone)
                print("Course: ", student.course)
            else:
                print("The student is not found..")


       



