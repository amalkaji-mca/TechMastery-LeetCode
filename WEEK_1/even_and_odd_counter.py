def count():
    try:
        n=int(input("Enter a limit:"))
    except ValueError as e:
        print(f"The limit must be integer {e}")
    lst=[]
    for i in range(n):
        try:
            lst.append(int(input("Enter an element:")))
        except ValueError as e:
            print(f"Element must be integer {e}")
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