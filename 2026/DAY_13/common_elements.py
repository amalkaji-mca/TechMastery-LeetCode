def main(lst1,lst2):
    s1=set(lst1)
    s2=set(lst2)
    result=s1&s2
    print(f"Common numbers: {result}")
while 1:
    try:
        n1=int(input("Enter no. of elements needed in the set 1:"))
        n2=int(input("Enter no. of elements needed in the set 2:"))
        break
    except ValueError:
        print("The limit must be integer")
        continue
lst1=[]
lst2=[]
for i in range(n1):
    while 1:
        try:
            num=int(input("Enter the element for set 1:"))
            break
        except ValueError:
            print("The limit must be integer")
            continue
    lst1.append(num)
for i in range(n2):
    while 1:
        try:
            num=int(input("Enter the element for set 2:"))
            break
        except ValueError:
            print("The limit must be integer")
            continue
    lst2.append(num)
if __name__=="__main__":
    main(lst1,lst2)