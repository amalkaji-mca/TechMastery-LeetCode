def nested():
    lst=[]
    while 1:
        try:
            n=int(input("Enter number of students:"))
            break
        except ValueError:
            print("Invalid input must be integer")
            continue
    for i in range(n):
        while 1:
            try:
                name=input("Enter name of the student:")
                mark=float(input("Enter mark obtained by the student:"))
                break
            except ValueError as e:
                print(f"Invalid input {e}")
        lst.append([name,mark])
    print(f"Student Records-:\n{lst}")
if __name__=="__main__":
    nested()