import heapq

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

MOVES = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}

def heuristic(state):
    distance = 0
    for i, value in enumerate(state):
        if value != 0:
            goal_position = GOAL.index(value)
            current_row, current_col = i // 3, i % 3
            goal_row, goal_col = goal_position // 3, goal_position % 3
            distance += abs(current_row - goal_row) + abs(current_col - goal_col)
    return distance

def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i], state[i + 1], state[i + 2])
    print()

def solve(start):
    priority_queue = []
    heapq.heappush(priority_queue, (heuristic(start), 0, start, []))
    visited = set()

    while priority_queue:
        f, g, state, path = heapq.heappop(priority_queue)
        if state in visited:
            continue
        visited.add(state)

        if state == GOAL:
            return path + [state]

        blank_position = state.index(0)
        for move in MOVES[blank_position]:
            new_state = list(state)
            new_state[blank_position], new_state[move] = new_state[move], new_state[blank_position]
            new_state = tuple(new_state)
            if new_state not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(new_state)
                heapq.heappush(priority_queue, (new_f, new_g, new_state, path + [state]))
    return None

start_state = (1, 2, 3,
               4, 0, 6,
               7, 5, 8)

solution = solve(start_state)
print(f"8-Puzzle solved in {len(solution) - 1} moves:")
for step in solution:
    print_puzzle(step)
