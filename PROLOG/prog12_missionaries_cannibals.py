from collections import deque

def is_valid(m_left, c_left):
    m_right = 3 - m_left
    c_right = 3 - c_left
    if m_left < 0 or c_left < 0 or m_right < 0 or c_right < 0:
        return False
    if m_left > 0 and c_left > m_left:
        return False
    if m_right > 0 and c_right > m_right:
        return False
    return True

def solve_missionaries_cannibals():
    start = (3, 3, 1)
    goal = (0, 0, 0)
    queue = deque([(start, [start])])
    visited = {start}
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        m, c, boat = state
        for dm, dc in moves:
            if boat == 1:
                next_state = (m - dm, c - dc, 0)
            else:
                next_state = (m + dm, c + dc, 1)
            if is_valid(next_state[0], next_state[1]) and next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [next_state]))
    return None

solution = solve_missionaries_cannibals()
print("Missionaries and Cannibals Solution (M_left, C_left, Boat_left):")
for step in solution:
    print(step)
