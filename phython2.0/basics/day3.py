# Accessing character in string using index

# str1 = "Hello"
# print(str1[4])


"""
Conditional statement: if, elif, else

if :
    syntax:
        if condtion:
            statement


if-else:
    syntax:
        if condition:
            statement
        else:
            statement

if-else-if:
    syntax:
        if condition:
            statement
        elif condition:
            statement
        elif condition:
            statement
        else:
            statement
"""

# age = 17
# if age >= 18:
#     print("You can vote")
# else:
#     print("You cannot vote")


# take marks as input and display grade
# marks = int(input("Enter total marks "))
# if marks >= 90:
#     print("Grade A")
# elif marks >= 80:
#     print("Grade B")
# elif marks >= 70:
#     print("Grade C")
# else:
#     print("Failed")


# check if number is greater than 10
# num =int(input("Enter number "))
# if num>=10:
#     print(f"{num} is greater than 10")
# else:
#     print(f"{num} is smaller than 10")


# check if number is positive,negative or zero
# num = int(input("Enter number "))
# if num > 0:
#  print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

# enter age and display "Child" if age<13, "Teen" if age<20 else "Adult"
# age = int(input("Enter age "))
# if age < 13:
#     print("Child")
# elif age < 20:
#     print("Teen")
# else:
#     print("Adult")

# enter traffic light color and display appropriate message: Red=Stop, Green=Go, Yellow=Get ready
# signal = input("Enter traffic signal ")
# if signal == "red":
#     print("Stop")
# elif signal == "yellow":
#     print("Get Ready")
# elif signal == "green":
#     print("Go")
# else:
#     print("Invalid choice")


"""
comparision operator: ==,!=,>,<,>=,<=
== : equal to
!=: not equal to
>: Greater than
<: Smaller than
>=: greater or equals to
<=:Smaller or equals to
"""
# a = 10
# b = 12
# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)

"""
Logical operator: and,or,not
and: both true
or: at least one true
not: negation
"""

# Example of and operator

# age = int(input("Enter age "))
# citizen = input("Are you a citizen: (y/n)")

# if age >= 18 and citizen == "y":
#     print("You can vote")
# else:
#     print("You cannot vote")


# Example of or operator
# if age<18 or person is student, then discount should be given

# is_student = False
# age = int(input("Enter age "))

# if age < 18 or is_student == True:
#     print("Discount given")
# else:
#     print("No discount")

# # Example of not operator
# a = False
# print(not a)