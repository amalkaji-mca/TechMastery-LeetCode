from math import sqrt
def square():
    while 1:
        try:
            n=int(input("Enter a number:"))
            break
        except ValueError:
            print("Number must be integer")
            continue
    m=sqrt(n)
    print(f"Square root: {m}")
if __name__=="__main__":
    square()