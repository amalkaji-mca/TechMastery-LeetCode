def sort(lst):
    n=len(lst)
    pass_display=1
    for i in range(n):
        for j in range(0,n-i-1):
            if lst[j]>lst[j+1]:
                lst[j],lst[j+1]=lst[j+1],lst[j]
        print(f"Pass {pass_display}: {lst}")
        pass_display+=1
    print("Sorted List:",lst)
if __name__=="__main__":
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
    print("Original list:",lst)
    sort(lst)