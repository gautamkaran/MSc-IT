# Aim: To train a Decision Tree classifier, visualize the tree, generate a confusion matrix, and calculate accuracy, precision, and recall.

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import *

# Dataset
df = pd.DataFrame({
    "Income": [20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95],
    "Credit": [450, 500, 550, 580, 600, 650, 700, 720, 750, 780, 800, 820, 850, 880, 900, 950],
    "Approved": [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
})

# Input and Output
X = df[["Income", "Credit"]]
y = df["Approved"]

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Train Model
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# Prediction and Evaluation
y_pred = model.predict(X_test)

print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred, zero_division=0))
print("Recall:", recall_score(y_test, y_pred, zero_division=0))
print("F1 Score:", f1_score(y_test, y_pred))

# Decision Tree Graph
plt.figure(figsize=(6, 6))
plot_tree(model, filled=True, feature_names=X.columns,
          class_names=["Rejected", "Approved"])
plt.title("Decision Tree")
plt.show()
