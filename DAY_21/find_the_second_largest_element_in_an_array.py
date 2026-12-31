def find():
    n=len(lst)
    large=lst[0]
    index=0
    c=0
    for i in range(n):
        if lst[i]>large:
            large=lst[i]
    second=None
    for i in range(n):
        if lst[i] != large and (second is None or lst[i] > second):
            second=lst[i]
            index=i
    if second is None:
        print("No distinct second largest element found.")
    else:
        print(f"Second largest: {second} at {index}")
if __name__=="__main__":
    while 1:
        try:
            n=int(input("Enter number of elements in the array (list):"))
            break
        except ValueError:
            print("The number must be integer")
            continue
    lst=[]
    for i in range(n):
        while 1:
            try:
                print(i+1,end='.')
                num=int(input("Enter a number:"))
                break
            except ValueError:
                print("Number must be integer")
                continue
        lst.append(num)
    find()