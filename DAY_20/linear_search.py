def linear_search(lst):
    n=len(lst)
    count=0
    while 1:
        try:
            target=int(input("Enter a number to search:"))
            break
        except ValueError:
            print("Number must be integer")
            continue
    for i in range(n):
        if lst[i]==target:
            count+=1
            print("Number at index",i)
    if count==0:
        print("Number not found")
    else:
        print(f"The number is {count} occured")
if __name__=="__main__":
    lst=[]
    while 1:
        try:
            n=int(input("Enter number of elements needed in the list:"))
            break
        except ValueError:
            print("Limit must be integer")
            continue
    for i in range(n):
        while 1:
            try:
                num=int(input("Enter a number:"))
                break
            except ValueError:
                print("number must be integer")
                continue
        lst.append(num)
    linear_search(lst)