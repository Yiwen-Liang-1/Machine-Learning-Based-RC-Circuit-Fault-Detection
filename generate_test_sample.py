# User can generate a new RC circuit test sample by customizing the resistance and capacitance they want to test

import numpy as np
import pandas as pd

Vin = 5

print("========================================")
print("       RC CIRCUIT FAULT DETECTION")
print("========================================")

R = float(input("Enter resistance (Ohms): "))
C = float(input("Enter capacitance (uF): ")) * 1e-6

t = np.linspace(0, 5, 500)
tau = R * C

# Calculate ideal voltage and current
Vc = Vin * (1 - np.exp(-t / tau))
I = (Vin / R) * np.exp(-t / tau)

# Add measurement noise
voltage_noise = np.random.normal(0, 0.01, 500)
current_noise = np.random.normal(0, 0.00001, 500)

Vc = Vc + voltage_noise
I = I + current_noise

# Combine voltage and current measurements
row = list(Vc) + list(I)

# Create column names
columns = [f"Vc_{i}" for i in range(500)]
columns += [f"I_{i}" for i in range(500)]

# Create DataFrame
df = pd.DataFrame([row], columns=columns)

# Save the sample
df.to_csv("test_sample.csv", index=False)

print("New circuit sample generated!")
print("Dataset shape:", df.shape)