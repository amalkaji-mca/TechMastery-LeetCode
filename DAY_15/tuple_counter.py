def count_elements(tp):
    print(f"Tuple: {tp}")
    print(f"Number of elements in the tuple: {len(tp)}")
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
    count_elements(tp)