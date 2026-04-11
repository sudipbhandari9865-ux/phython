# control flow statement: break,continue,pass

# Break: stops loop imediately upon satisfying condition

# for i in range(1,10):
#     if i == 6:
#         break
#     print(i,end="")

#     print("Loop terminated")


    #print first 5 even number(1,20)


    # count = 0
    # for i in range(1,21):
    #     if i % 2 == 0:
    #         print(i,end="")
    #         count += 1

    #         if count == 5:
    #             break


# continue:skips the current iteration and moves to the next iteration
#   for i in range(1,6):
#    if i == 3:
#      continue
#    print(i)


   # pass: placeholder







# Reverse a number
# input: 123 output: 321

# num =int(input("Enter a number"))
# rev = 0
# while num > 0:
#   digit = num % 10
#   rev = rev * 10 + digit
#   num //= 10

#   print(f"Reversed number:{rev}")


#   """
#   input:123
#   1st iteration:
#   digit:3
#   rev=0*10+3
#   num=12
#   2nd iteration
#   digit:2
#   rev=3*10+2=32
#   num=1
#   3rd iteration:
#   digit:1
#   rev=32*10+1=321
#   num=0
#   """

  # check whether a number is palindrome or not

# num = int(input("Enter a number"))
# num1 = num
# rev = 0
# while num > 0:
#     digit = num % 10
#     rev = rev = 10+ digit
#     num //= 10

#     if rev == num1:
#         print("palindrone")
#     else:
#       print("Not palindrome")



# for num in range(1,11):
#     for i in range (1,11):
#            print(f"{num}*{i} = {num*i}")