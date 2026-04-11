'''
Basic data types in python: int,float,string,boolean

phython decides the data type automatically based on
the value assinged to the variable

int:Whole number
float:decimal number (1.5,3.6)
str:aplphnumerical character,("abc","ram")
bool:true,false

typecasting:converting one data type toanother

'''

a = 10
b = 20
name = "dammar"
is_active = False

a,b,c,d = 10,20,3,"Hello word"

name = input("Enter name")
print(name)
print(type(name))
age = int(input("Enter age"))
print(age)
print(type(age))

# # take 2 numbers from user and display their sum
# a = float("Enter first number")
# b = float("Enter second number")
# print(a+b)

# #Arithmatic operator:+,-,*,%,//,**
# print(a-b)
# print(a+b)
# print(a/b)
# print(a%b)
# print(a // b)
# print(a**b) # a^b

# # take 2 numbers and display their printda
# a = int(input("Enter first name"))
# b = int(input("Enter second name"))
# print(a**b)

# # # take radius as input and calculate area sof circle
# r = float(input("Enter radius "))
# area = 3.14 * r * r
# print(area)












# take student name ,age,mark in 5 subjects and display their total,aveage marks
name = input("Enter name")
age = int(input("Enter age"))
sub1 = int(input("Enter marks in subject 1"))
sub2 = int(input("Enter marks in subject 2"))
sub3 = int(input("Enter marks in subject 3"))
sub4 = int(input("Enter marks in subject 4"))
sub5 = int(input("Enter marks in subject 5"))

total = sub1+sub2+sub3+sub4+sub5
average = total/5

print(f"Name = {name}")
print(f"Age = {age}")
print(f"Total marks = {total}")
print(f"Average marks = {average}")


# string manipulation

# concatenation

# str1 = "Hello"
# str2 = "Word"
# print(str1+""+str2)

# #Repetition
# print((str1+"\n")+3)

# #lenght
# print(len(str1))