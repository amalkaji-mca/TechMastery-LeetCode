def counter():
    st=input("Enter a word:")
    count=0
    for i in st:
        if i.isalpha():
            if i.lower() in 'aeiou':
                count+=1
    print(f"Number of vowels: {count}")
if __name__=='__main__':
    counter()