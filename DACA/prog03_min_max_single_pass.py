def find_min_max(arr):
    minimum = arr[0]
    maximum = arr[0]
    for x in arr[1:]:
        if x < minimum:
            minimum = x
        if x > maximum:
            maximum = x
    return minimum, maximum

arr = [34, 12, 78, 5, 92, 19, 41]
mn, mx = find_min_max(arr)
print("Array:", arr)
print("Minimum:", mn)
print("Maximum:", mx)
