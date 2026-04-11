'''
sequence data in python:these datatype stores multiple values in one variable
#List, tuple,Dictionary,set

1.List:it is a collection pf items which is ordered
changable(mutable)and allow duplicate values

'''


# mylist = [10,20,50,70,10,20]
# print(mylist)

# frutis = ["apple","banana","orange","kivi"]
# print(frutis)
# print(frutis[0])
# print(frutis[-1])


# multi = [["apple"],["banana"],["orange"],["kivi"]]
# print(frutis)
# print(frutis[0])
# print(frutis[-1])





"""
method of list:
append(),sort(),remove(),pop(),reverse(),len(),clean(),count(),index()

"""

# num = [1,2,3,6,4,2,1,0,80]
# num.append(40) #add item in the last index of list
# num.sort() #sort list
# num.remove(80) # remove given item
# num.pop(5) #  remove item at given index,if not given then removes the last index
# num.reverse() # reverse the list
# print(num.count(2)) #return count of occurance of item in list
# print(num.index(2)) # returns index of an item in list
# print(num)

# slicing in list
# fruits = ["apple","banana","orange","kivi","graphs"]

# print(fruits[1:4])
# print(fruits[:3])
# print(fruits[1:])
# print(fruits[:5:2])
# print(fruits[::2])
# print(fruits[::-1])


 
# lst[]
# n = int(inpu)t("Enter size of list"))
# print("Enter data")
# for i in range(n):
#     Data = int(input("data:"))
#     lst.append(data)
# print(1st)



#searching

# fruits = ["apple","banana","orange","kivi","graphs"]

# target = ("Enter target").lower()
# for i in fruits:
#     if i == target:
#         print(f"found{target}at {fruits.index(i)}index")
#     else:
#         print("target not found")


#list comprehension
# syntax:
    #new_list=[expression for item in iterable]

# list of squer numbers from 1-5

#normal way

# lst =[]
# for i in range(1,6):
#     lst.append(i=i)
#     print(lst)


# using list comprension

# lst = [i for i in range(1,11) if 1%2 ==0]
# print(lst)

# even numbers between 1-10
# even = [i for i in range(1,11) if i % 2 == 0]
# print(even)

# odd = [ i for i in range(1,11) if i % 2 ! = 0]
# print(odd)