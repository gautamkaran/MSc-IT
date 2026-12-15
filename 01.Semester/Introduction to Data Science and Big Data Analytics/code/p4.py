# Aim: Linear Regression Model for Prediction : Build a Simple Linear Regression model in Python (e.g., predicting house prices using area or predicting sales based on advertisement spend). Evaluate the model using RMSE, MSE, and R2 score. Plot the regression line and interpret the coefficients.

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Dataset
df = pd.DataFrame(
    {
        "Ad_Spend": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
        "Sales": [15, 25, 35, 45, 55, 65, 75, 85, 95, 105],
    }
)

# Input and Output
x = df[["Ad_Spend"]]
y = df["Sales"]

# Train Model
model = LinearRegression()
model.fit(x, y)

# Display Results
print("Intercept:", model.intercept_)
print("Coefficient:", model.coef_[0])

# Prediction
prediction = model.predict(pd.DataFrame({"Ad_Spend": [120]}))
print("Predicted Sales for Ad Spend 120:", prediction[0])

# Regression Graph
plt.scatter(x, y, label="Actual Data")
plt.plot(x, model.predict(x), label="Regression Line")
plt.xlabel("Advertisement Spend")
plt.ylabel("Sales")
plt.title("Linear Regression - Sales Prediction")
plt.legend()
plt.show()
