print("====STUDENT MANAGEMENT SYSTEM====")
name=input("Enter student Name:")
marks=float(input("Enter marks:"))

if marks<0 or marks>100:
    print("Invalid marks entered!please enter 0 to 100.")
elif marks>=80:
    print("Student:",name)
    print("Grade:A+")
    print("Result:Passed")
elif marks>=70 and marks<80:
    print("Student:",name)
    print("Grade:A")
    print("Result:Passed")
elif marks>=60 and marks<70:
    print("Student:",name)
    print("Grade:A-")
    print("Result:Passed")
elif marks>=50 and marks<60:
    print("Student:",name)
    print("Grade:B")
    print("Result:Passed")
elif marks>=40 and marks<50:
    print("Student:",name)
    print("Grade:C")
    print("Result:Passed")
else:
    print("Student:",name)
    print("Grade:F")
    print("Result:Failed")