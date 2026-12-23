def calculate_sum(tp):
    s=0
    for i in tp:
        s+=i
    return s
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
    print(f"Sum: {calculate_sum(tp)}")