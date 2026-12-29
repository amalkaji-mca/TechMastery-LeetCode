def linear_search(lst):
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
    linear_search(lst)