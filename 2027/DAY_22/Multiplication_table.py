if __name__=="__main__":
    while 1:
        try:
            num=int(input("Enter a number:"))
            break
        except ValueError:
            print("Number must be integer")
            continue
    for i in range(1,11):
        print(f"{i}X{num}={i*num}")