# Aim: To apply K-Means clustering to a customer dataset using age, income and spending score, determine the optimal number of clusters using the Elbow Method, and visualize the clusters using a scatterplot

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Customer Dataset
df = pd.DataFrame({
    "Age": [20, 22, 25, 28, 30, 35, 40, 42, 45, 48, 50, 55],
    "Income": [20, 22, 25, 28, 30, 35, 60, 65, 70, 75, 80, 85],
    "Spending": [80, 85, 75, 90, 70, 65, 20, 25, 30, 15, 35, 10]
})

# Scale Features
X = StandardScaler().fit_transform(df)

# Elbow Method
wcss = []
for k in range(1, 7):
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(X)
    wcss.append(model.inertia_)

plt.plot(range(1, 7), wcss, marker="o")
plt.xlabel("Number of clusters (K)")
plt.ylabel("WCSS")
plt.title("Elbow Method")
plt.show()

# Apply K-Means
model = KMeans(n_clusters=2, random_state=42, n_init=10)
df["Cluster"] = model.fit_predict(X)

# Cluster Visualization
plt.scatter(df["Income"], df["Spending"], c=df["Cluster"], cmap="viridis", s=100)
plt.xlabel("Income (Thousands)")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.colorbar(label="Cluster")
plt.show()

print(df)
