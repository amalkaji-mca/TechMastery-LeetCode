def simple():
    while True:
        try:
            age=int(input("Enter your age:"))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
        if age<0:
            print("Invalid age. Age cannot be negative.")
            continue
        else:
            print(f"Your age is: {age}")
            break
if __name__=="__main__":
    simple()