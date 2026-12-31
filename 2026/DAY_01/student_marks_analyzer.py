def analyzer():
    dic={}
    while 1:
        try:
            dic["name"]=input("Enter your name:")
            dic['maths']=int(input("Enter marks obtained for maths:"))
            dic["english"]=int(input("Enter marks obtained for english:"))
            dic["science"]=int(input("Enter marks obtained for science:"))
            break
        except ValueError as e:
            print("Value must be incoreect",e)
            continue
    total=dic['maths']+dic['english']+dic['science']
    avg=total/3
    print(f"Student : {dic['name']}")
    print(f'Total : {total}')
    print(f'Average : {avg}')
    if avg>=50:
        print("Result : Pass")
    else:
        print("Result : Fail")
if __name__=='__main__':
    analyzer()