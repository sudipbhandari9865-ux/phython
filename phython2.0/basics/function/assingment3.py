#create list of 5 fruits and display it
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

print("List of fruits:", fruits)

#print the first  and last element of list
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

print("First element:", fruits[0])
print("Last element:", fruits[-1])

#take 5 numbers from user and store it in list
numbers = []

for i in range(5):
    num = int(input("Enter number: "))
    numbers.append(num)

print("List of numbers:", numbers)

#remove an element from list
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

fruits.remove("Mango")

print("Updated list:", fruits)

#sort list in descending order
numbers = [5, 2, 9, 1, 7]

numbers.sort(reverse=True)

print("Sorted list (descending):", numbers)

#reverse a list using slicing

# list[t]: ['Grapes', 'Orange', 'Mango', 'Banana', 'Apple']
# fruits[::-1] = fruits  # replaces original list with reversed version
# print(t)

#store at least 20 numbers in list and print only even numbers
numbers = [5, 12, 7, 20, 33, 44, 18, 27, 8, 16, 2, 19, 21, 28, 36, 40, 50, 11, 14, 9]

print("Even numbers in the list:")
for num in numbers:
    if num % 2 == 0:
        print(num, end=" ")

#store at least 20 numbers in list and print only odd numbers
numbers = [5, 12, 7, 20, 33, 44, 18, 27, 8, 16, 2, 19, 21, 28, 36, 40, 50, 11, 14, 9]

print("Odd numbers in the list:")
for num in numbers:
    if num % 2 != 0:
        print(num, end=" ")