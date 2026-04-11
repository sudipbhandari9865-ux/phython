'''
 fil;e handling: allows to manipulate file(create,write data to ,read data from files)

 steps:
   1.open file
   2.perform operation(read/write)
   close file

syntax:
    file = open('file_name','mode')
'''


# modes:
'''
write mode(w):
   create new file if dosen't exist
   deletes old content if file already exites
'''


#Example:

# file=open('data.text','w')
# file.write("hii")
# file.close()

'''
read mode: r
    reads content from file
    file must exists
'''

# try:
#     file=open('data.txt','r')
#     data=file.read()
#     print(data)
#     file.close()
# except FileNotFoundError:
#     print("file not found")



'''
append mode: a
   add data at the end of file
   doesn't overwrite old content
   create file if it doesn't exists
'''

# file=open('data.txt','a')
# file.write("\nhello word")
# file.close()

'''
ReadWrite: r+
   file must exists
   can read and write
'''
# file=open('data.txt','r+')
# print(file.read())
# file.write("\nthis is new data")
# file.close()

'''
write + read: w+
   delete old data
   can write and read
'''

# file=open('data.txt','w+')
# file.write("this is new data")
# file.seek(0)
# print("file.read()")
# file.close()


"""
append + read: a+
    create file if it does't exists
    initial pointer at the end of file
"""

# file=open('data.txt','a+')
# file.write("\nThis is new data")
# file.seek(0)
# print(file.read())
# file.close()


# with open('data.txt','r') as file:
#     print(file.read())

# Saving user input
# name = input("Enter Name ")
# age = input("Enter age ")

# with open("student.txt", "a") as file:
#     file.write(f"Name:{name} Age:{age}\n")

# print("Data Saved Successfull")