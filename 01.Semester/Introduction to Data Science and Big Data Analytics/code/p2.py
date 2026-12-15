# Aim: Exploratory Data Analysis and Visualization : Perform full Exploratory Data Analysis (EDA) on a dataset such as Titanic or Iris. Generate at least 5 visualizations (histogram, scatterplot, boxplot, heatmap, pairplot) and write a short interpretation for each graph.


import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Dataset
df = sns.load_dataset("titanic")

# 2. Handle Missing Values
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])

# 3. Histogram
plt.hist(df["age"], bins=20)
plt.title("Histogram of Age")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# 4. Scatter Plot
sns.scatterplot(x="age", y="fare", data=df, hue="survived")
plt.title("Age vs Fare")
plt.show()

# 5. Box Plot
sns.boxplot(x="sex", y="age", data=df)
plt.title("Age vs Sex")
plt.show()

# 6. Correlation Heatmap
corr = df.select_dtypes(include="number").corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 7. Pair Plot
sns.pairplot(df, vars=["age", "fare", "pclass", "sibsp", "parch"], hue="survived")

plt.show()
