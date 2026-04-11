# check whether given number is armstrong or not

def check_armstrong(num):
    temp=num
    length = len(str(num))
    total = 0


    while temp > 0:
        digit = temp % 10
        total += digit**length
        temp //= 10


        if total == num:
            return print("armstrong")
        else:
            return print("not armstrong")
check_armstrong(8208)