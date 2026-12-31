# print("NNUMBER AUTOMATION SYSTEM")
# numberLimit=int(input("Enter: "))
# total=0
# for number in range(1,numberLimit+1):
#     if number%2==0:
#         print("Ever nember:",number)
#     else:
#         print("Odd number: ",number)



#     total +=number

# print("sum is:",total)



##password Lock
correct_password="123456"

attempt=0
while attempt<3:
    password =input("Enter password: ")
    if password==correct_password:
        print("Login succesfull")
        break
    else:
        attempt +=1
        print("Wrong password")
        print("Attempt remaining: ",3-attempt)
if attempt==3:
    print("Account locked")