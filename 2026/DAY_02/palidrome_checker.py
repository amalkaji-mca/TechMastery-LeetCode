def counter():
    num=input("Enter a string: ")
    n=len(num)
    reverse=''
    for i in range(n-1,-1,-1):
        reverse+=num[i]
    if num==reverse:
        print("Palidrome")
    else:
        print("Not Palidrome")
if __name__=='__main__':
    counter()