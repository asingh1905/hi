from collections import deque

def monkey_banana():
    start = ('door', 'window', False, False)
    queue = deque([(start, [])])
    visited = {start}
    positions = ['door', 'window', 'center']

    while queue:
        (monkey, box, on_box, has_banana), actions = queue.popleft()
        if has_banana:
            return actions

        if not on_box:
            for pos in positions:
                if pos != monkey:
                    state = (pos, box, False, False)
                    if state not in visited:
                        visited.add(state)
                        queue.append((state, actions + [f"Monkey walks from {monkey} to {pos}"]))

            if monkey == box:
                for pos in positions:
                    if pos != box:
                        state = (pos, pos, False, False)
                        if state not in visited:
                            visited.add(state)
                            queue.append((state, actions + [f"Monkey pushes box from {box} to {pos}"]))

                state = (monkey, box, True, False)
                if state not in visited:
                    visited.add(state)
                    queue.append((state, actions + [f"Monkey climbs onto box at {box}"]))
        else:
            if monkey == 'center':
                state = (monkey, box, True, True)
                if state not in visited:
                    visited.add(state)
                    queue.append((state, actions + ["Monkey grasps the banana"]))
    return None

plan = monkey_banana()
print("Monkey Banana Problem Solution:")
for step_num, action in enumerate(plan, 1):
    print(f"{step_num}. {action}")
