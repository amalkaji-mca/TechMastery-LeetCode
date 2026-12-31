def main(lst):
    s=set(lst)
    print(f"Unique numbers: {s}")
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
if __name__=="__main__":
    main(lst)