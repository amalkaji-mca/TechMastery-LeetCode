def reverser():
    num=input("Enter a string: ")
    n=len(num)
    reverse=''
    for i in range(n-1,-1,-1):
        reverse+=num[i]
    print(reverse)
if __name__=='__main__':
    reverser()