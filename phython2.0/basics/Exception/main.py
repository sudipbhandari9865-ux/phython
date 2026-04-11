'''
Exception handling:

types of exception:
 i.zerodivideError:
 ii.TypeError:
 iii.valueError:
 iv. nameerror:
 v.indexerror:
 vi.key error:
 vii.improterror:
'''

#example

# a =int(input("Enter a number"))
# b =int(input("Enter a number"))

# print(a/b)

# print("hello")

# try:
#     result = a/b
#     print(a/b)
# except:
#     print("Error Occured")



# print("hello")

#TypeError

# a=10
# b="10"
# try:
#     sum = a+b
#     print(sum)
# except TypeError:
#     print("Type Error Occurred")

#name error
# try:
#     print(a)
# except NameError:
#     print("NameError")

# lst =[2,4,6,8,10,12]
# # print(lst[10])
# try:
#     print(lst[10])
# except IndexError:
#     print("Indesx Error")


# student = {
#     "name":"dammar",
#     "age": 22,
#     "city": "dhangadhi"
# }
# try:
#    print(student["name"])
#    print(student["age"])
#    print(student["city"])
#    print(student["marks"])
# except KeyError:
#    print("key error:key not found")


# value error

# try:
#     num=int(input("Enter a number"))
#     print(num)
# except ValueError:
#     print("value error")

try:
    a=int(input("Enter a number"))
    print(100/a)
except ZeroDivisionError:
    print("zerodivisionerror: cannot divide by zero")
except ValueError:
    print("valueerror:")
finally:
    print("this is final block")