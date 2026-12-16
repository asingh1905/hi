def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [10, 25, 30, 45, 50]
target = 30
index = linear_search(arr, target)
print("Array:", arr)
print("Target:", target)
print("Index:", index)
