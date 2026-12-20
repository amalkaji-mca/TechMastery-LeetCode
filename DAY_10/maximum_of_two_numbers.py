def maximum(a,b):
    if a>b:
        return a
    elif a<b:
        return b
    else:
        return "Equal"
while 1:
    try:
        a=int(input("Enter first number:"))
        b=int(input("Enter second number:"))
        break
    except ValueError:
        print("The number must be integer")
        continue
s=maximum(a,b)
if str(s).isalpha():
    print(f"The number is {s}")
else:
    print(f"Maximum: {s}")