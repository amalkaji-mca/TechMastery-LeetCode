name=input("Enter your name:")
while 1:
    try:
        age=int(input("Enter your age:"))
    except ValueError:
        print("Age must be integer")
        continue
    else:
        if age<0 or age>130:
            print("Age must be 0 or more and not more than 130")
            continue
        else:
            break
course=input("Enter your course name:")
college=input("Enter your college name:")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"College: {college}")