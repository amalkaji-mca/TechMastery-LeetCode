import calculator
def calculate():
    while True:
        try:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            break
        except ValueError:
            print("Numbers must be integer")
            continue
    s=calculator.add(a,b)
    d=calculator.sub(a,b)
    print(f"Sum={s} and difference={d}")
if __name__=='__main__':
    calculate()