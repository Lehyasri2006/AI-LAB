# Value Iteration in Grid World

import numpy as np

# Grid size
rows = 4
cols = 4

# Special positions
goal = (3, 3)
pit = (1, 3)
start = (0, 0)

# Actions
actions = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}

# Parameters
gamma = 0.9
theta = 0.0001

# Initialize values
V = np.zeros((rows, cols))

# Check valid movement
def move(state, action):
    r, c = state
    dr, dc = action

    nr = r + dr
    nc = c + dc

    if 0 <= nr < rows and 0 <= nc < cols:
        return (nr, nc)

    return state


# Reward function
def reward(state):
    if state == goal:
        return 10
    elif state == pit:
        return -10
    else:
        return -1


# Value Iteration
while True:
    delta = 0
    new_V = V.copy()

    for r in range(rows):
        for c in range(cols):

            state = (r, c)

            if state == goal or state == pit:
                continue

            values = []

            for action in actions.values():
                next_state = move(state, action)

                value = reward(next_state)

                if next_state != goal and next_state != pit:
                    value += gamma * V[next_state]

                values.append(value)

            new_V[state] = max(values)

            delta = max(
                delta,
                abs(new_V[state] - V[state])
            )

    V = new_V

    if delta < theta:
        break


# Extract optimal policy
policy = {}

for r in range(rows):
    for c in range(cols):

        state = (r, c)

        if state == goal:
            policy[state] = "G"
            continue

        if state == pit:
            policy[state] = "P"
            continue

        best_action = None
        best_value = float("-inf")

        for name, action in actions.items():
            next_state = move(state, action)

            value = reward(next_state)

            if next_state != goal and next_state != pit:
                value += gamma * V[next_state]

            if value > best_value:
                best_value = value
                best_action = name

        policy[state] = {
            "UP": "^",
            "DOWN": "v",
            "LEFT": "<",
            "RIGHT": ">"
        }[best_action]


# Display results
print("VALUE ITERATION - GRID WORLD")
print("-----------------------------")

print("\nValue Function:")
print(np.round(V, 2))

print("\nOptimal Policy:")

for r in range(rows):
    for c in range(cols):
        print(policy[(r, c)], end="  ")
    print()

print("\nStart Position:", start)
print("Goal Position:", goal)
print("Pit Position:", pit)
print("\nOptimal Policy Generated Successfully!")
