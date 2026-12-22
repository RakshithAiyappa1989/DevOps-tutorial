marks = int(input("Enter the marks : "))

# #  Initial statements
# if(marks > 90):
#     print("Your grade is 'A'")
# elif(marks > 80 and marks < 90):
#     print("Your grade is 'B'")
# elif(marks > 70 and marks < 80):
#     print("Your grade is 'C'")
# elif(marks > 60 and marks < 70):
#     print("Your grade is 'D'")
# else:
#     print("Your grade is 'F'")

# optimsed version 
if(marks > 90):
    grade = "A"
elif(marks > 80 and marks < 90):
    grade = "B"
elif(marks > 70 and marks < 80):
    grade = "C"
elif(marks > 60 and marks < 70):
    grade = "D"
else:
    grade = "F"

print("Your grade is " + grade)