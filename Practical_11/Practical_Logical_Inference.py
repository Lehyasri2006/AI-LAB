# Logical Inference using Propositional Logic
# Real-world example: Rain and Road Safety

# Initial facts
facts = {"Rain"}

# Knowledge base: IF conditions THEN conclusion
rules = [
    ({"Rain"}, "Wet_Ground"),
    ({"Wet_Ground"}, "Slippery_Road"),
    ({"Slippery_Road"}, "Drive_Slowly"),
    ({"Rain"}, "Use_Umbrella")
]

# Forward Chaining Algorithm
def forward_chaining(facts, rules):

    inferred = True

    while inferred:
        inferred = False

        for conditions, conclusion in rules:

            if conditions.issubset(facts):
                if conclusion not in facts:

                    facts.add(conclusion)
                    print("Inferred:", conclusion)

                    inferred = True

    return facts


# Main program
print("LOGICAL INFERENCE SYSTEM")
print("------------------------")

print("\nInitial Facts:", facts)

# Perform inference
result = forward_chaining(facts, rules)

print("\nFinal Conclusions:")

for fact in sorted(result):
    print(fact)

print("\nLogical Inference Completed Successfully!")
