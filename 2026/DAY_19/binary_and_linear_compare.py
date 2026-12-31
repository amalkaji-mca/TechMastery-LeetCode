def binary_search(lst):
    while 1:
        try:
            search=int(input("Enter a number to search:"))
            break
        except ValueError as e:
            print("Number must be integer",e)
            continue
    n=len(lst)
    f=0
    for i in range(n):
        if lst[i]==search:
            f=1
            print("Element found at index",i)
    if f==0:
        print("Element not found")
    copyy=lst.copy()
    for i in range(n):
        for j in range(0,n-1-i):
            if copyy[j]>copyy[j+1]:
                copyy[j],copyy[j+1]=copyy[j+1],copyy[j]
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if copyy[mid]==search:
            print("Number found at index",mid)
            break
        elif search<copyy[mid]:
            high=mid-1
        else:
            low=mid+1
    else:
        print("Number not found")
if __name__=="__main__":
    lst=[]
    while True:
        try:
            n=int(input("Enter number of elements needed in the list:"))
            break
        except ValueError:
            print("Number must be integer")
            continue
    for i in range(1,n+1):
        while 1:
            try:
                print(i,end=".")
                num=int(input("Enter a number:"))
                break
            except ValueError:
                print("Number must be integer:")
        lst.append(num)
    binary_search(lst)