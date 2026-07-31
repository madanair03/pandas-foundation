import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

print("--- STEP 1: Loading & Cleaning Data ---")

df = pd.read_csv(r'D:\datascience\projects\car_data.csv')

df_cleaned = pd.get_dummies(df, columns=['Fuel_Type'], drop_first=True)

print("Cleaned Dataset looks like this:")
print(df_cleaned.head(), "\n")

y = df_cleaned['Selling_Price']
X = df_cleaned.drop('Selling_Price', axis=1)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("--- STEP 2: Training the Model ---")
model = LinearRegression()
model.fit(X_train, y_train)
print("Model training complete!\n")

print("--- STEP 3: Evaluating the Model ---")
predictions = model.predict(X_test)

for actual, predicted in zip(y_test, predictions):
    print(f"Actual Price: ${actual} | Model Guessed: ${predicted:.2f}")

accuracy = r2_score(y_test, predictions)
print(f"\nModel Accuracy (R-squared score): {accuracy:.2f}")

print("\n--- Predicting a New Car ---")
new_car = pd.DataFrame({
    'Year': [2018],
    'km_driven': [55000],
    'Fuel_Type_Petrol': [1] 
})

estimated_price = model.predict(new_car)
print(f"The model estimates this car should cost: ${estimated_price[0]:.2f}")