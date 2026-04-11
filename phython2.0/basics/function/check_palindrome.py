'''
functiom:is a block of code that performs specific task and run only when

syntax:
  def func_name(param1,param2):
  statement
  code
  logic
  return values

  func_name()
'''

# # #example
# # def Greet():
#     print("hello word")

# # Greet()



# # #types of function

# # # function with no parametr and no return value
# # def Greet():
# #     print("hello word")

# # Greet()

# # #function with parameter and no return value
# # #name=parameter,dammer=argument
# # def Greet(name):
# #     print(f"Hello word")

# # Greet("dammer")


# # # function with no parameter but return value
# # def Greet():
# #     str = "hellow word"
# #     return str
# # a = Greet()
# # Greet()
# # print(Greet())

# # #function with parameter and return value
# # def add(a,b):
# #     sum = a+b
# #     return sum


# # print(add(4,5))



# # #defult agrument function

# # def Greet(name="dammar"):
# #     print(f"hello {name}")


# #     Greet()
# #     Greet("dammar")



# # # keyword argument function

# # def students(name,age,add):
# #     print(f"name: {name}, age: {age}, add: {add}")


# # students(age=22,name="dammar",add="dhangadhi")


# # variable length argument

# # def add(*args):
# #     total = 0
# #     for i in args:
# #           total += i
# #     return total

# #     print(add(1,2,3,4))
# #     print(add(5,6,7,8,9))