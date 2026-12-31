def read(tp):
    while 1:
        try:
            search=int(input("Enter a number to search an element:"))
            break
        except ValueError:
            print("The number must be integer")
            continue
    c=tp.count(search)
    if c==0:
        print("Element not found")
    else:
        print(f"The number occurs {c} times")
        print(f"The first index of the element is {tp.index(search)}")
n=int(input("Enter number of elements:"))
tp=()
for i in range(n):
    while 1:
        try:
            num=int(input("Enter a number:"))
            break
        except ValueError:
            print("The number must be integer")
            continue
    tp=tp+(num,)
if __name__=="__main__":
    read(tp)