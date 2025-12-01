list1 = [31, 92, 23, 4, 5,7,17]
list2 = [43, 56, 7, 17, 82]
intersection = list(filter(lambda x: x in list2, list1))
print("Common elements:", intersection)
