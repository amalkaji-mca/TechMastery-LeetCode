def read(lst):
    e=0
    o=0
    for i in lst:
        if i%2==0:
            e+=1
        else:
            o+=1
    print(f"Even={e}")
    print(f"Odd={o}")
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