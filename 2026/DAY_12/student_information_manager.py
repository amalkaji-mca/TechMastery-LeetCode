def main():
    std={}
    while 1:
        try:
            name=input("Enter student name:")
            age=int(input("Enter age of the student:"))
            mark=int(input("Enter mark scored by the student:"))
            break
        except ValueError as e:
            print("Invalid input",e)
            continue
    std["Name"]=name
    std["Age"]=age
    std["Mark"]=mark
    print(f"Name: {std["Name"]}")
    print(f"Age: {std["Age"]}")
    print(f"Mark: {std["Mark"]}")
if __name__=="__main__":
    main()