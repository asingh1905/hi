def find_roll_number(roll_numbers, target):
    for i in range(len(roll_numbers)):
        if roll_numbers[i] == target:
            return i + 1
    return -1

roll_numbers = [101, 104, 108, 112, 115, 120]
target = 112
pos = find_roll_number(roll_numbers, target)
print("Roll Numbers:", roll_numbers)
print("Search Roll Number:", target)
if pos != -1:
    print("Position (1-based):", pos)
else:
    print("Roll number not found")
