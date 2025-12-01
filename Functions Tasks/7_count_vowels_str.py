def count_vowels(s):
    vowels="aeiouAEIOU"
    count=0
    for i in s:
        if i in vowels:
            count+=1
    return count
    
s=input("Enter a string: ")
print(f"Number of Vowels in the string: {count_vowels(s)}")        
        