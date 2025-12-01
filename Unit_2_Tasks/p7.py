set1 = {1, 2, 3, 4}
set2 = {3, 5, 7, 9}

union_set = set1.union(set2)
intersection_set = set1.intersection(set2)
difference_set1 = set1.difference(set2)  # Elements in set1 but not in set2
difference_set2 = set2.difference(set1)  # Elements in set2 but not in set1

print("Union:", union_set)
print("Intersection:", intersection_set)
print("Difference (set1 - set2):", difference_set1)
print("Difference (set2 - set1):", difference_set2)
