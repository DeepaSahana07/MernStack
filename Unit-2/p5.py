list1=list(map(int,input("Enter list values: ").split()))
print("List : ", list1)

# Method 1 : Using slicing

print("Slicing:")
rev_list=list1[::-1]
print("Reversed list : ",rev_list)

#Method 2 : Using reverse() method
print("Using reverse() :")
list1.reverse()
print("Reversed list : ",list1)

#Method 3 : Using the reversed() function

print("Using reversed() :")
reversed_list = list(reversed(list1))
print("Reversed list : ",list1)
