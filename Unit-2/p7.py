old_list=list(map(int,input("Enter list values : ").split()))

new_list=[]

print("List : ",old_list)

for i in old_list:
    if i not in new_list:
        new_list.append(i)
print("Updated List : ",new_list)        
