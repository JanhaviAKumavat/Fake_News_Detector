#pip install pandas numpy scikit-learn flask joblib

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load Datasets

fake = pd.read_csv("Fake.csv")
true = pd.read_csv("True.csv")

#Use only first 1000 fake news rows
# fake = fake[["text"]].head(1000)
# true = True[["text"]].head(1000)

# Add fake label
fake["label"] = 0
true["label"] = 1

# combine datasets
data = pd.concat([fake, true])

# shuffle data
data = data.sample(frac = 1)

#Input and output

X = data["text"]
y = data["label"]

#Convert text into numbers

vectorizer = TfidfVectorizer(stop_words="english")

X_vectorized = vectorizer.fit_transform(X)

# Split data

X_train, X_test, y_train, y_test = train_test_split(

X_vectorized,
y,
test_size=0.2,
random_state=42

)

# Create LR model

model = LogisticRegression()

# Train model

model.fit(X_train, y_train)

# Prediction

y_pred = model.predict(X_test)

# Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# Save files

joblib.dump(model, "model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("Model Saved Successfully")