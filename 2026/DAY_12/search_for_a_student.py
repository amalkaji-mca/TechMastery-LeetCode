def search():
    std={}
    for i in range(3):
        while 1:
            try:
                name=input("Enter student name:")
                mark=int(input("Enter mark scored by the student:"))
                break
            except ValueError as e:
                print("Invalid input",e)
                continue
        std[name]=mark
    se=input("Enter the name of the student to find:")
    if se in std:
        print(f"Mark: {std[se]}")
    else:
        print("Student not found")
if __name__=="__main__":
    search()