def rank_students(students):
    students.sort(key=lambda x: x[1])
    return students
if __name__=="__main__":
    students=[]
    while 1:
        try:
            n=int(input("Enter number of students:"))
            break
        except ValueError:
            print("Invalid limit must be integer")
            continue
    for i in range(n):
        name=input("Enter student name:")
        while 1:
            try:
                mark=float(input("Enter mark scored by the studnet (0-100)"))
            except ValueError:
                print("Mark must be integer or decimal number and btw 0 and 100")
                continue
            else:
                if mark<0 or mark>100:
                    print("Mark must between 0 and 100")
                    continue
                else:
                    break
        students.append([name,mark])
    lst=rank_students(students)
    c=1
    print("Rank\t\tName\t\tMark")
    for i in range(n-1,-1,-1):
        print(f"{c}\t\t{lst[i][0]}\t\t{lst[i][1]}")
        c+=1

        