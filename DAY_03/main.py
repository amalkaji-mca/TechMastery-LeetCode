def safe():
    while 1:
        try:
            n1=int(input("Enyer first number:"))
            m2=int(input("Enter second number:"))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
        try:
            d=n1/n2
            print("Answer: ",d)
            break
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")
            continue
if __name__=="__main__":
    safe()