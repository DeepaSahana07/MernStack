num = int(input("Enter the number of terms: "))

first = 0
second= 1

print("Fibonacci sequence:")
# Print the first two terms
if num >= 1:
    print(first)
if num >= 2:
    print(second)

# Generate the Fibonacci sequence
for i in range(2, num):
    next = first + second
    print(next)
    # Update the terms
    first = second
    second = next

'''
# Taking input from the user
num_terms = int(input("Enter the number of terms: "))

# First two terms of the Fibonacci sequence
a, b = 0, 1

# Generating the Fibonacci sequence
print("Fibonacci sequence:")
for c in range(num_terms):
    print(a, end=" ")
    a, b = b, a + b

'''