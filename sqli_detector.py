import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv('sqli_dataset.csv')

X = data['query']
y = data['label']

# Convert text to numbers
vectorizer = CountVectorizer()
X_vector = vectorizer.fit_transform(X)

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X_vector, y, test_size=0.2
)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# Test input
test_query = ["admin"]
test_vector = vectorizer.transform(test_query)

prediction = model.predict(test_vector)

if prediction == 1:
    print("Potential SQL Injection detected!")
else:
    print("Normal Query.")
    