def find_list():
    even=0
    odd=0
    for i in lst:
        if i%2==0:
            even+=1
        else:
            odd+=1
    return even,odd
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
    even_list,odd_list=find_list()
    print(f"Occurance of even={even_list}")
    print(f"Occurance of odd={odd_list}")