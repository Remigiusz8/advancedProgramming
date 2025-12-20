def list_operations(list1: list, list2: list) -> list:
    list3 = list1 + list2
    list3 = list(set(list3))
    list_powered = [i**3 for i in list3]
    return list_powered


list1 = [1, 3, 5, 2]
list2 = [5, 6, 7, 9]
print(list_operations(list1, list2))
