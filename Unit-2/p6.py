list1=(list(map(int,input("Enter list valus: ").split())))

item=int(input("Enter an elemnent: "))

count=0
n=len(list1)
for i in range(0,n):
    if item == list1[i]:
        count+=1
print("Occurrences of ",item," in the list : ",count)

#Method 2
count=0
for i in list1:
    if i==item:
        count+=1
print("Occurrences of ",item," in the list : ",count)        


#Method 3
occurrences = sum(1 for x in list1 if x == item)
print("Occurrences of ",item," in the list : ",occurrences)
        
        


