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
    while 1:
        try:
            search=input("Enter the name of the student to search:").lower()
            break
        except ValueError:
            print("Invalid input enter name")
            continue
    f=0
    for i in lst:
        if i[0].lower()==search:
            print(f"Mark: {i[1]}")
            f=1
    if f==0:
        print("No such student found")
if __name__=="__main__":
    nested()