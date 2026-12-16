def binary_search_iterative(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def binary_search_recursive(arr, low, high, target):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, mid + 1, high, target)
    else:
        return binary_search_recursive(arr, low, mid - 1, target)

arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target = 23
print("Array:", arr)
print("Target:", target)
print("Iterative Index:", binary_search_iterative(arr, target))
print("Recursive Index:", binary_search_recursive(arr, 0, len(arr) - 1, target))
