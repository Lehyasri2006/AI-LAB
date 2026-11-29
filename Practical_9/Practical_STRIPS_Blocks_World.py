# Blocks World Planning using STRIPS

from collections import deque

# Initial state
initial_state = {
    ("ontable", "A"),
    ("ontable", "B"),
    ("clear", "A"),
    ("clear", "B"),
    ("handempty",)
}

# Goal state
goal_state = {
    ("on", "A", "B"),
    ("ontable", "B"),
    ("clear", "A"),
    ("handempty",)
}

blocks = ["A", "B"]


# Generate possible STRIPS actions
def get_actions(state):

    actions = []

    for x in blocks:

        # Pick up block
        pre = {
            ("ontable", x),
            ("clear", x),
            ("handempty",)
        }

        if pre.issubset(state):
            actions.append((
                "Pick up " + x,
                pre,
                {("holding", x)},
                {("ontable", x), ("clear", x), ("handempty",)}
            ))

        # Put down block
        pre = {("holding", x)}

        if pre.issubset(state):
            actions.append((
                "Put down " + x,
                pre,
                {("ontable", x), ("clear", x), ("handempty",)},
                {("holding", x)}
            ))

        for y in blocks:

            if x == y:
                continue

            # Stack block X on block Y
            pre = {
                ("holding", x),
                ("clear", y)
            }

            if pre.issubset(state):
                actions.append((
                    "Stack " + x + " on " + y,
                    pre,
                    {("on", x, y), ("clear", x), ("handempty",)},
                    {("holding", x), ("clear", y)}
                ))

            # Unstack block X from block Y
            pre = {
                ("on", x, y),
                ("clear", x),
                ("handempty",)
            }

            if pre.issubset(state):
                actions.append((
                    "Unstack " + x + " from " + y,
                    pre,
                    {("holding", x), ("clear", y)},
                    {("on", x, y), ("clear", x), ("handempty",)}
                ))

    return actions


# Apply an action to a state
def apply_action(state, action):

    name, pre, add, delete = action

    new_state = set(state)
    new_state.difference_update(delete)
    new_state.update(add)

    return frozenset(new_state)


# BFS planning algorithm
def solve(initial, goal):

    queue = deque([(frozenset(initial), [])])
    visited = {frozenset(initial)}

    while queue:

        state, plan = queue.popleft()

        if goal.issubset(state):
            return plan

        for action in get_actions(state):

            new_state = apply_action(state, action)

            if new_state not in visited:
                visited.add(new_state)

                new_plan = plan + [action[0]]

                queue.append((new_state, new_plan))

    return None


# Main program
print("STRIPS BLOCKS WORLD PLANNING")
print("----------------------------")

print("Initial State:")
for fact in sorted(initial_state):
    print(fact)

print("\nGoal State:")
for fact in sorted(goal_state):
    print(fact)

plan = solve(initial_state, goal_state)

print("\nPlanning Steps:")

if plan:
    for i, step in enumerate(plan, 1):
        print("Step", i, ":", step)

    print("\nGoal Achieved Successfully!")
else:
    print("No plan found.")
