def find():
    large=lst[0]
    index=0
    n=len(lst)
    for i in range(n):
        if lst[i]>large:
            large=lst[i]
            index=i
    print(f"Largest Number: {large} at index: {index}")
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