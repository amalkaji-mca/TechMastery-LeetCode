def square(a):
    sq=a*a
    return sq
while 1:
    try:
        num=int(input("Enter a number:"))
        break
    except ValueError:
        print("The number must be integer")
        continue
s=square(num)
print(f"Square= {s}")
