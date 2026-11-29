
Bayesian Network / Probabilistic Classifier Using Naive Bayes

Aim

To develop a simple probabilistic classifier using the Naive Bayes algorithm and perform inference for prediction or diagnosis using Python.

Problem Statement

Build a probabilistic classifier that predicts a disease based on symptoms such as fever, cough, and fatigue using probability-based inference.

Technologies Used

- Python 3
- Scikit-learn
- Gaussian Naive Bayes

Algorithm

1. Import the GaussianNB classifier from Scikit-learn.
2. Prepare the training dataset containing symptoms.
3. Assign class labels to the training data.
4. Create and train the Naive Bayes model.
5. Accept symptom values from the user.
6. Predict the disease using the trained model.
7. Calculate and display prediction probabilities.

Input Features

Feature| Description
Fever| 1 = Yes, 0 = No
Cough| 1 = Yes, 0 = No
Fatigue| 1 = Yes, 0 = No

Installation

Install the required library:

pip install scikit-learn

Execution

Run the Python program:

python Practical_Bayesian_Classifier.py

Sample Output

Naive Bayes Classifier
----------------------

Do you have Fever? (1=Yes, 0=No): 1
Do you have Cough? (1=Yes, 0=No): 1
Do you have Fatigue? (1=Yes, 0=No): 1

Prediction Result:
Predicted Disease: Flu

Prediction Probabilities:
Cold : 1.98 %
Flu : 98.02 %

Result

Successfully implemented a probabilistic classifier using the Naive Bayes algorithm and performed prediction with Scikit-learn.

Conclusion

The practical demonstrates how probability-based machine learning algorithms can be used for classification and prediction.

Note

This project uses a small artificial dataset for educational purposes only. It is not intended for actual medical diagnosis.
