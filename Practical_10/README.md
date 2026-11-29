# Practical 10: Value Iteration in Grid World

## Aim

To implement Value Iteration for a Grid World environment and generate an optimal policy for sequential decision-making.

## Problem Statement

Implement a simple Grid World environment where an AI agent learns the best actions to reach a goal state while avoiding negative rewards using the Value Iteration algorithm.

## Algorithm

1. Initialize a 4 × 4 Grid World.
2. Define the starting position, goal position and pit position.
3. Define possible actions: UP, DOWN, LEFT and RIGHT.
4. Assign rewards for reaching the goal, pit and other states.
5. Initialize the value of all states to zero.
6. Apply the Value Iteration algorithm.
7. Update state values using the Bellman equation.
8. Repeat until the values converge.
9. Extract the optimal policy by selecting the best action for each state.
10. Display the value function and optimal policy.

## Technologies Used

- Python 3
- NumPy
- Reinforcement Learning
- Value Iteration

## Concepts Used

- Markov Decision Process (MDP)
- State and Actions
- Rewards
- Discount Factor
- Bellman Equation
- Optimal Policy

## Installation

Install the required library:

```bash
pip install numpy
```

## How to Run

```bash
python Practical_Value_Iteration_Grid_World.py
```

## Sample Output

```text
VALUE ITERATION - GRID WORLD
-----------------------------

Value Function:
[Calculated state values]

Optimal Policy:
>  >  >  v
^  ^  ^  v
^  ^  >  v
^  >  >  G

Optimal Policy Generated Successfully!
```

## Result

Successfully implemented the Value Iteration algorithm in a Grid World environment and generated an optimal policy using Python.

## Conclusion

This practical demonstrates how Value Iteration is used in Reinforcement Learning to calculate optimal state values and select the best actions for achieving a goal.
