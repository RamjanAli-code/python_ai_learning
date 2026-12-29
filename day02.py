# marks=65
# if marks >= 40:
#     print("Passed")

# age=15
# if age >= 18:
#     print("You are adult")

# age=int(input("Enter your age:"))
# if age>=18:
#     print("You are adult")
# else:
#     print("You are not adult")

# marks=int(input("Enter your marks:"))
# if marks>=80:
#     print("A+")
# elif marks>=70 and marks<80:
#     print("A")
# elif marks>=60 and marks<70:
#     print("A-")
# elif marks>=50 and marks<60:
#     print("B")
# elif marks>=40 and marks<50:
#     print("C")
# else:
#     print("F")

# age=22
# has_id=True
# if age>=18 and has_id==True:
#     print("Entry allowed")
# else:
#     print ("Entry not allowed")

# has_id=True
# has_phone=False
# if has_id or has_phone:
#     print("Register Allowed")
# else:
#     print("Register Not Allowed")

# is_blocked=False
# if not is_blocked:
#     print("Account is active")


#nested if else
# age=23
# has_id=True
# if age>=18:
#     if has_id:
#         print("You can enter")
#     else:
#         print("ID is required")
# else:
#     print("You are underage")

#marketplace role based access control
# user_name=input("Enter your username:")
# user_role=input("Enter your role: ").upper()

# if user_role=="ADMIN":
#     print("Welcome",user_name)
#     print("You have fully access to the marketplace")
# elif user_role=="SELLER":
#     print("Welcome",user_name)
#     print("You can add and manage your products")
# elif user_role=="CUSTOMER":
#     print("Welcome",user_name)
#     print("You can browse and purchase products")
# else:
#     print("Invalid role. Access denied.")


# practice01
# num =int (input("Enter a number:"))
# if num%2==0:
#     print(num,"is even")
# else:
#     print(num,"is odd")

# practice02
# correct_username="ramjan"
# correct_password="1234"
# user_name=input("Enter your username:")
# password=input("Enter your password:")
# if user_name==correct_username:
#     if password==correct_password:
#         print("Welcome to Login",user_name)
#     else:
#         print("Invalid password")
# else:
#     print("Invalid user name")

#practice3
user_age=int(input("Enter your age: "))
if user_age<0:
    print("Invalid age! please enter a valid age")
elif user_age<=12:
    print("You are a child")
elif user_age<=19:
    print("You are a teenager")
elif user_age<=59:
    print("You are an adult")
elif user_age>=60:
    print("You are a senior citizen")