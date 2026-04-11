# Tuple: is a collection of data which is ordered, immutable(cannot be changed once declaired)
# example:

# t = (10, 20, 30, 40)
# print(type(t))
# print(t)

# tuple with single element
# t=("string",)
# print(type(t))

# indexing in tuple
# colors=("red","orange","blue")
# print(colors[0])

# slicing in tuple
# colors=("red","orange","blue","green","purple")
# print(colors[1:4])
# print(colors[:3])
# print(colors[2:])
# print(colors[::-1])


# Tuple is immutable
# t = (10, 50, 60)
# print(t[0])
# t[0]=20 # throws error

"""
Methods in tuple
1. count():return how many times an element appeared in tuple
2. index():return index of element
3. len(): return size of tuple
"""

t = (10, 50, 60, 60, 50, 10, 40)
print(t.count(60))
print(t.index(60))
print(len(t))