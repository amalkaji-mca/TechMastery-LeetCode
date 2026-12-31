def calculate_statistics(students):
    n=len(students)
    total=0
    h=students[0][1];nh=students[0][0]
    s=students[0][1];ns=students[0][0]
    for i in students:
        total+=i[1]
        if h<i[1]:
            h=i[1]
            nh=i[0]
        if s>i[1]:
            s=i[1]
            ns=i[0]
    if h==0 and s==0:
        nh='All Students'
        ns='All Students'
    avg=total/n
    return total,avg,h,nh,s,ns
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
if __name__=="__main__":
    total,avg,h,nh,s,ns=calculate_statistics(students)
    print("Total=",total)
    print(f"Average= {avg}")
    print(f"Highest mark={h} and scored by {nh}")
    print(f"Lowest mark={s} and scored by {ns}")