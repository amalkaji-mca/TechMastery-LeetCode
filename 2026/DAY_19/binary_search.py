def binary_search(lst):
    while 1:
        try:
            search=int(input("Enter a number to search:"))
            break
        except ValueError as e:
            print("Number must be integer",e)
            continue
    n=len(lst)
    low=0
    high=n-1
    while low<=high:
        mid=(low+high)//2
        if lst[mid]==search:
            print("Number found at index",mid)
            break
        elif search<lst[mid]:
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
    for i in range(n):
        for j in range(0,n-1-i):
            if lst[j]>lst[j+1]:
                lst[j],lst[j+1]=lst[j+1],lst[j]
    binary_search(lst)