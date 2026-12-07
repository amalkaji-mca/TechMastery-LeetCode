def checker():
    dic={}
    while 1:
        try:
            dic['Rice']=int(input("Enter no. of rice packets left:"))
            dic['Milk']=int(input("Enter no. of milk packets left:"))
            dic['Bread']=int(input("Enter no. of bread packets left:"))
            dic['Eggs']=int(input("Enter no. of eggs left:"))
            dic['Sugar']=int(input("Enter no. of sugar packets left:"))
            break
        except ValueError as e:
            print("Value must be incoreect",e)
            continue
    stock=0
    out=0
    for i in dic:
        if dic[i]>0:
            stock+=1
        if dic[i]==0:
            out+=1
    print(f"Products in stock: {stock}")
    print(f"Products out of stock: {out}")
    print("Out of stock:")
    for io in dic:
        if dic[io]==0:
            print(io)
if __name__=='__main__':
    checker()