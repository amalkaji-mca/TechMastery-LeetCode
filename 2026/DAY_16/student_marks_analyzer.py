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
    highest=0
    new=' '
    total=0
    for i in lst:
        total+=i[1]
        if i[1]>highest:
            highest=i[1]
            new=i[0]
    avg=total/n
    print(f"Total: {total}\nAverage: {avg}")
    print(f"Highest score by {new}\nScore: {highest}")
if __name__=="__main__":
    nested()