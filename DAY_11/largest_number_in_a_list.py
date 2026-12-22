def read(lst):
    a=lst[0]
    for i in lst:
        if i>a:
            a=i
    print(f"Largest={a}")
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
read(lst)