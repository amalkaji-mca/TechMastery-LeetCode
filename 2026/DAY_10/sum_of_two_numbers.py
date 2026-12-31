def calculate_sum(a,b):
    return a+b
while 1:
    try:
        a=int(input("Enter first number:"))
        b=int(input("Enter second number:"))
        break
    except ValueError:
        print("The number must be integer")
        continue
result=calculate_sum(a,b)
print("Sum=",result)