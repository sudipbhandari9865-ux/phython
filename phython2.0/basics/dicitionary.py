'''
Dictionary: collection of data in key:value pair

syntax:
dict_name={
   key1:value1,
   key2:value2,
   key3:value,
   .
   .
   .
   .
   key-n:value-n 
}

properties
    mutable
    key-value pair
    key are unique
    values can be duplicate
    un
'''

#example:

student = {
    "name":"dammar",
    "age": 22,
    "city": "dhangadhi"
}


#Acessing values:
# using key

print(student["name"])
print(student["age"])
print(student["city" ])

#  using get()method:
# print(student.get("city"))

# looping through dictionary

# looping through key

# for k in student:
# print(k)



# looping through values
# for v in student.values():
#     print(v)


# for k,v in student.items():
#     print(k,v)

'''
methods in dictionary:

get(): accessing values using key
keys(): return all the key in dict
values():returns all the values in dict
items():returns key-value pair
update():add new data or update existing data
pop():remove using key
popitem():remove last item
clear():removes all data
copy():create a copy of dict
'''

#update exsiting data
# student.update({"age: 22"})

# add new data using upadate()
# student.update({"rool":10})
#print(student)

# student.pop("age")
#print(student)

#student.popitem()
#print(student)

#student.clear()
#print(student)

#student1=student.copy()


d = {}
n = int(input("how many data"))
for i in range(1,1+n):
    name = input("Enter name")
    age = int(input("Enter age"))
    d[name] = age
    print(d)