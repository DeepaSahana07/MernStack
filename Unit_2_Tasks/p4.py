'''set1 = {1, 2, 3, 4}
set2 = {3, 5, 7, 9}

if set1 & set2:  
    print("The sets have elements in common:", set1 & set2)
else:
    print("The sets have no elements in common.")'''

set1 = {1, 2, 3, 4}
set2 = {3, 5, 7, 9}

common_elements = set1.intersection(set2)

if common_elements:
    print("The sets have elements in common:", common_elements)
else:
    print("The sets have no elements in common.")
