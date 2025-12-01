list1=list(map(int,input("Enter list values : ").split()))
pos1=int(input("Enter 1st position: "))
pos2=int(input("Enter 2nd position: "))

if len(list1) > pos1 and len(list1) > pos2:
    print("List: ",list1)
    list1[pos1-1],list1[pos2-1]=list1[pos2-1],list1[pos1-1]
    print("Swapped List : ",list1)