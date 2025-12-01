def gcd(a,b):
    while b!=0:
        a,b = b, a % b
    return a

a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
print(f"GCD ({a},{b}) = {gcd(a,b)} ")    