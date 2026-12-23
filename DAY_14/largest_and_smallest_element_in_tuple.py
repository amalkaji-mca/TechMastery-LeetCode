def read(tp):
    small=tp[0]
    large=tp[0]
    for i in tp:
        if i<small:
            small=i
        if i>large:
            large=i
    print(f"Smallest Number: {small}")
    print(f"Largest Number: {large}")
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