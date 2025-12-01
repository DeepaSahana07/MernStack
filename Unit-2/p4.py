list1=list(map(int,input("Enter list values: ").split()))
num=int(input("Enter the element to be found: "))
if num in list1:
        print(num," exists in list")
else:
    print(num," doesn't exists in list")    
