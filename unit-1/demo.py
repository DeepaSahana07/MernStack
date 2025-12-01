import re

text="Order ID: 12345"
numbers = re.findall(r"\d+",text)
print(numbers)