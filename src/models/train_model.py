import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# LOAD DATA
file_path = "data/processed/processed_feedback.csv"
df = pd.read_csv(file_path)

# FEATURES AND TARGET
X = df["cleaned_feedback"]
y = df["category"]

# TF-IDF
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# TRAIN / TEST SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y,
    test_size=0.5,
    random_state=42
)

# MODEL TRAINING
model = LogisticRegression()
model.fit(X_train, y_train)

# PREDICTIONS
y_pred = model.predict(X_test)


# EVALUATION
print("Model Training Complete!")
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred, zero_division=0))