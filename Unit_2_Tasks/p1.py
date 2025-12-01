dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

merged_dict = dict1.copy()  # Create a copy to avoid modifying dict1
merged_dict.update(dict2)   # Merge dict2 into the copy

print(merged_dict)
