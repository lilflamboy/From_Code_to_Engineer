# Exercise 1: Basic input
'''
student_name = input("Enter your name: ")
print("Hello", student_name)
'''
# Exercise 2: Multiple inputs
'''
student_name = input("Enter your name: ")
student_college = input("Enter your college name: ")
career_goal = input("Enter your career goal: ")

print("\nHello", student_name)
print("You study at", student_college)
print("Your career goal is", career_goal)
'''
#Exercise 3: Converting input into an integer
'''
age = int(input("Enter your age:"))
future_age = age + 5
print("\nIn 5 years, \nyou will be", future_age,"years old.")
'''
# Exercise 4: 
'''
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
result = num1 + num2
print("The sum of", num1, "and", num2, "is", result)
'''
#Exercise 5:
'''
length = float(input("Enter the Length of the rectangle: "))
width = float(input("Enter the Width of the rectangle: "))
area = length * width
print("The area of the rectangle is: ", area)
'''
#Exercise 6:
maths_marks = float(input("Enter your Maths marks: "))
science_marks = float(input("Enter your Science marks: "))
french_marks = float(input("Enter your French marks: "))
total_marks = maths_marks + science_marks + french_marks
average_marks = total_marks / 3
print("\nYour total marks are:", total_marks)
print("Your average marks are:", average_marks)