def search_element(tp, target):
    if target in tp:
        print("Number found")
    else:
        print("Number not found")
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
while 1:
    try:
        target=int(input("Enter a number to search:"))
        break
    except ValueError:
        print("The number must be integer")
        continue
if __name__=="__main__":
    search_element(tp, target)