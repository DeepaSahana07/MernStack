age1=int(input("Enter the age of 1st person"))
age2=int(input("Enter the age of 2nd person"))
age3=int(input("Enter the age of 3rd person"))
if age1 > age2:
    if age1 > age3:
        print(age1,"is the oldest")
    else:
        print(age3,"is the oldest")  
else:
    if age2 > age3:
        print(age2,"is the oldest")
    else:
        print(age3,"is the oldest")              
        