def read(lst):
    s=0
    for i in lst:
        s+=i
    return s
while 1:
    try:
        n=int(input("Enter no. of elements needed in the list:"))
        break
    except ValueError:
        print("The limit must be integer")
        continue
lst=[]
for i in range(n):
    while 1:
        try:
            num=int(input("Enter the element:"))
            break
        except ValueError:
            print("The limit must be integer")
            continue
    lst.append(num)
result=read(lst)
print("Sum=",result)