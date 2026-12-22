def search():
    std={}
    while 1:
        try:
            n=int(input("Enter number of students:"))
            break
        except ValueError as e:
            print("Invalid input",e)
            continue
    for i in range(n):
        while 1:
            try:
                name=input("Enter student name:")
                mark=int(input("Enter mark scored by the student:"))
                break
            except ValueError as e:
                print("Invalid input",e)
                continue
        std[name]=mark
        total=0
        highest=0
        new=' '
    for i in std:
        if std[i]>highest:
            new=i
            highest=std[i]
        total+=std[i]
    print(f"Total: {total}")
    print(f"Average: {total/n}")
    print(f"Topper: {new}")
    print(f"Highest Mark: {highest}")
if __name__=="__main__":
    search()