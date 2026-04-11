#Program to ignore multiple of 3, range(1,21)
for i in range(1, 21):
    if i % 3 == 0:
        continue
    print(i)


#Program to print 1st five odd numbers between 1-20
count = 0

for i in range(1, 21):
    if i % 2 != 0:   # check odd number
        print(i)
        count += 1
    if count == 5:   # stop after 5 odd numbers
        break

#Program to find sum of even numbers from 1 to n
n = int(input("Enter value of n: "))
sum = 0

for i in range(1, n + 1):
    if i % 2 == 0:   # check even number
        sum += i

print("Sum of even numbers:", sum)

#program to find 1st number divisible by 7 between 1-100
for i in range(1, 101):
    if i % 7 == 0:
        print("First number divisible by 7 is:", i)
        break