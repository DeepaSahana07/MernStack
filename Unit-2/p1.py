list1=list(map(int,input("Enter list values: ").split()))
print("List : ",list1)
if len(list1) > 1:
    list1[0],list1[-1]=list1[-1],list1[0]
print("Updated list : ",list1)