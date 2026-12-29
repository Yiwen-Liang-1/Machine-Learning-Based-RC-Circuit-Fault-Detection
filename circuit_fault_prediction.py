# This program uses the trained model to predict which circuit condition that the test sample entered by the user falls under.

import joblib

# LOAD THE TRAINED MODEL
model = joblib.load("rc_fault_model.pkl")

print("Trained model loaded successfully!")


import pandas as pd

# LOAD NEW CIRCUIT MEASUREMENTS
new_data = pd.read_csv("test_sample.csv")

print("\nNew circuit sample loaded!")
print("Input shape:", new_data.shape)


# PREDICT CIRCUIT CONDITION
# Predict the circuit condition
prediction = model.predict(new_data)

# Calculate prediction probabilities
probabilities = model.predict_proba(new_data) # returns the estimated probability of each class

print("\nPredicted circuit condition:", prediction[0])

print("\nPrediction probabilities:")

# Display probability for each condition
for label, probability in zip(model.classes_, probabilities[0]):
    print(f"{label}: {probability * 100:.2f}%")