def read(tp):
    print("Tuple:",tp)
    print(f"First element: {tp[0]} and last element: {tp[-1]}")
    print(f"Number of elements={len(tp)}")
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