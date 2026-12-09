def safe():
    while 1:
        try:
            num=int(input("Enter a number:"))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
    print("You entered:",num)
if __name__=="__main__":
    safe()