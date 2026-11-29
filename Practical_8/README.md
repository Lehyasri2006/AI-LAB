# Practical 8
Practical 8: Mini AI Application – Text Classification

Aim

To develop a mini AI application for text classification using Machine Learning and understand its ethical and explainability considerations.

Algorithm

1. Import the required libraries from Scikit-learn.
2. Prepare the training dataset containing positive and negative sentences.
3. Convert text into numerical features using CountVectorizer.
4. Create a Multinomial Naive Bayes classifier.
5. Train the model using the training dataset.
6. Accept a sentence from the user.
7. Predict whether the sentence is Positive or Negative.
8. Display the classification result and prediction probabilities.

Technologies Used

- Python 3
- Scikit-learn
- CountVectorizer
- Multinomial Naive Bayes

Features

- Accepts text input from users.
- Classifies text into Positive or Negative categories.
- Uses Machine Learning for prediction.
- Displays prediction probabilities.

Installation

pip install scikit-learn

How to Run

python Mini_AI_Text_Classification.py

Sample Input

Enter a sentence: I love this product

Sample Output

AI Text Classification Application
----------------------------------

Classification Result: Positive

Ethical Considerations

1. Privacy: Protect user-entered information.
2. Bias: Use balanced and representative training data.
3. Fairness: Avoid unfair classification of different opinions.
4. Transparency: Inform users that predictions are AI-generated.
5. Accuracy: Predictions may sometimes be incorrect.

Explainability Considerations

- Uses word frequency to understand text patterns.
- Displays prediction probabilities.
- Uses an understandable classification algorithm.
- Predictions should be interpreted with caution.

Result

Successfully developed a mini AI text classification application using Python and Scikit-learn, along with an analysis of ethical and explainability considerations.

Conclusion

This practical demonstrates the use of Artificial Intelligence in text classification and highlights the importance of fairness, transparency, privacy, and explainability.
