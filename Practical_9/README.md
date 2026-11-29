# Practical 9
# Practical 9: Blocks World Planning Using STRIPS

## Aim

To implement a simple AI planning problem using STRIPS representation for the Blocks World problem.

## Problem Statement

Implement a Blocks World planning problem in which blocks are moved from an initial state to a desired goal state using predefined actions and conditions.

## Algorithm

1. Define the initial state of the blocks.
2. Define the goal state.
3. Specify the available actions such as Pick Up, Put Down, Stack and Unstack.
4. Define the preconditions for each action.
5. Define the add effects and delete effects.
6. Apply valid actions to generate new states.
7. Use Breadth-First Search to find a valid sequence of actions.
8. Stop when the goal state is achieved.

## Technologies Used

- Python 3
- Collections Library
- STRIPS Planning
- Breadth-First Search (BFS)

## Concepts Used

- Artificial Intelligence Planning
- STRIPS Representation
- Initial State
- Goal State
- Preconditions
- Add Effects
- Delete Effects

## Sample Output

```text
STRIPS BLOCKS WORLD PLANNING
----------------------------

Planning Steps:
Step 1 : Pick up A
Step 2 : Stack A on B

Goal Achieved Successfully!
```

## Result

Successfully implemented a Blocks World planning problem using STRIPS representation and Breadth-First Search in Python.

## Conclusion

This practical demonstrates how Artificial Intelligence planning techniques can be used to achieve a desired goal by applying predefined actions, preconditions and effects.
