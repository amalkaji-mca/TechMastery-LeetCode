def linear_search(lst):
    n=len(lst)
    count=0
    g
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