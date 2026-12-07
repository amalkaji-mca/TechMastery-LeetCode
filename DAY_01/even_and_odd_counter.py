def count():
    while 1:
        try:
            n=int(input("Enter a limit:"))
            break
        except ValueError as e:
            print(f"The limit must be integer {e}")
            continue
    lst=[]
    for i in range(n):
        while 1:
            try:
                lst.append(int(input("Enter an element:")))
                break
            except ValueError as e:
                print(f"Element must be integer {e}")
                continue
    even=0
    odd=0
    for io in lst:
        if io%2==0:
            even+=1
        else:
            odd+=1
    print(f"Number of even numbers={even}")
    print(f"Number of odd numbers={odd}")
if __name__=='__main__':
    count()