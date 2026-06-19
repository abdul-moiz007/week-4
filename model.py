import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Step 1: Load cleaned data
data = pd.read_csv("data/clean_posts.csv")

# Step 2: Create dummy sentiment labels (for learning purpose)
data["sentiment"] = ["positive" if i % 2 == 0 else "negative" for i in range(len(data))]

# Step 3: Split data
X = data["Text"]
y = data["sentiment"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 4: Convert text into numbers
vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Step 5: Train model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Step 6: Predictions
predictions = model.predict(X_test_vec)
confidence = model.predict_proba(X_test_vec).max(axis=1)

# Step 7: Accuracy
accuracy = accuracy_score(y_test, predictions)
print("Model Accuracy:", accuracy)

# Step 8: Save output
output = pd.DataFrame({
    "post": X_test,
    "sentiment": predictions,
    "confidence": confidence
})

output.to_csv("data/predictions.csv", index=False)

print("Predictions saved successfully!")