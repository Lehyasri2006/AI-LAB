# Naive Bayes Probabilistic Classifier
# Disease Prediction using Symptoms

from sklearn.naive_bayes import GaussianNB

# Training data
# Symptoms: Fever, Cough, Fatigue
X = [
    [1, 1, 1],
    [1, 1, 0],
    [1, 0, 1],
    [0, 1, 1],
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
    [0, 0, 0],
    [1, 1, 1],
    [0, 1, 0],
    [1, 0, 0],
    [0, 0, 1]
]

# Disease labels
y = [
    'Flu', 'Flu', 'Flu', 'Flu',
    'Flu', 'Cold', 'Cold', 'Cold',
    'Flu', 'Cold', 'Cold', 'Cold'
]

# Create and train the model
model = GaussianNB()
model.fit(X, y)

print("Naive Bayes Classifier")
print("----------------------")

# Take symptoms as input
fever = int(input("Do you have Fever? (1=Yes, 0=No): "))
cough = int(input("Do you have Cough? (1=Yes, 0=No): "))
fatigue = int(input("Do you have Fatigue? (1=Yes, 0=No): "))

# Make prediction
new_data = [[fever, cough, fatigue]]

prediction = model.predict(new_data)

probability = model.predict_proba(new_data)

print("\nPrediction Result:")
print("Predicted Disease:", prediction[0])

print("\nPrediction Probabilities:")
for disease, prob in zip(model.classes_, probability[0]):
    print(disease, ":", round(prob * 100, 2), "%")
