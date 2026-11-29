# Practical 11: Logical Inference Using Propositional Logic

## Aim

To represent a real-world problem using Propositional Logic and perform logical inference to derive conclusions using an AI reasoning approach.

## Problem Statement

Represent a real-world situation involving rain and road safety using propositional logic and derive conclusions using the Forward Chaining algorithm.

## Algorithm

1. Define the initial facts.
2. Create a knowledge base containing IF-THEN rules.
3. Initialize the Forward Chaining algorithm.
4. Check whether the conditions of each rule match the available facts.
5. If the conditions are satisfied, derive a new conclusion.
6. Add the new conclusion to the fact set.
7. Repeat the process until no new facts can be inferred.
8. Display all the final conclusions.

## Technologies Used

- Python 3
- Propositional Logic
- Forward Chaining
- Artificial Intelligence

## Concepts Used

- Knowledge Representation
- Logical Reasoning
- Knowledge Base
- Facts and Rules
- Forward Chaining
- Logical Inference

## Sample Output

```text
LOGICAL INFERENCE SYSTEM
------------------------

Initial Facts: {'Rain'}

Inferred: Wet_Ground
Inferred: Slippery_Road
Inferred: Drive_Slowly
Inferred: Use_Umbrella

Final Conclusions:
Drive_Slowly
Rain
Slippery_Road
Use_Umbrella
Wet_Ground

Logical Inference Completed Successfully!
```

## Result

Successfully represented a real-world problem using Propositional Logic and derived conclusions using the Forward Chaining algorithm in Python.

## Conclusion

This practical demonstrates how Artificial Intelligence uses logical reasoning and inference rules to derive new conclusions from known facts and information.
