def f(x):
    return -(x - 5) ** 2 + 25

def hill_climbing(start):
    current = start
    while True:
        next_state = current + 1
        if f(next_state) > f(current):
            current = next_state
        else:
            break
    return current

start = 0
result = hill_climbing(start)
print("Starting point:", start)
print("Maximum point:", result)
print("Maximum value:", f(result))
