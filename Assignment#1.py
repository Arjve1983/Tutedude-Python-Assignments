#                           Module 2: Basic Python Concepts
'''
Task 1: Perform Basic Mathematical Operations
Problem Statement: Write a Python program that does the following:
1.  Takes two numbers as input from the user.
2.  Performs the basic mathematical operations on these two numbers:
o	Addition
o	Substraction
o	Multiplication
o	Division

Sol:'''
num1=int(input("Enter 1st number: "))
num2=int(input("Enter 2nd number: "))
print()
Addition=num1+num2
print("Addition: ",Addition)
Substraction=num1-num2
print("Substraction: ",Substraction)
Multiplication=num1*num2
print("Multiplication: ",Multiplication)
Division=round(num1/num2,2)
print("Division: ",Division)

'''
Task 2: Create a Personalized Greeting
Problem Statement: Write a Python program that:
1.  Takes a user's first name and last name as input.
2.  Concatenates the first name and last name into a full name.
3.  Prints a personalized greeting message using the full name.

Sol'''

Fname=input("Enter you first name: ")
Lname=input("Enter your last name: ")
Full_name=Fname+" "+Lname+"!"
print("Hello,",Full_name,"Welcome to the Python program.")