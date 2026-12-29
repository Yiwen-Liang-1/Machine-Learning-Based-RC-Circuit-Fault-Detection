# Takes in user input and generates samples used for training the random forest

import numpy as np
import pandas as pd

print("========================================")
print("       RC CIRCUIT DATASET GENERATOR")
print("========================================")

# Define the five circuit conditions (in a dictionary)
conditions = {}

# Ask the user to enter resistance and capacitance ranges
for label in ["Normal", "R too high", "R too low", "C too high", "C too low"]:

    print(f"\nEnter component ranges for: {label}")

    # Resistance range
    R_min = float(input("Minimum resistance (Ohms): "))
    R_max = float(input("Maximum resistance (Ohms): "))

    # Capacitance range
    C_min = float(input("Minimum capacitance (uF): ")) * 1e-6
    C_max = float(input("Maximum capacitance (uF): ")) * 1e-6

    # Store the ranges
    conditions[label] = (R_min, R_max, C_min, C_max)


# Ask the user for measurement noise
print("\n========== MEASUREMENT NOISE ==========")

voltage_noise_std = float(
    input("Voltage noise standard deviation (V): ")
)

current_noise_std = float(
    input("Current noise standard deviation (A): ")
)

# Ask the user for the number of simulations
print("\n========== DATASET SETTINGS ==========")

samples_per_condition = int(
    input("Number of samples per condition: ")
)


# Display all configured ranges
print("\n========== CONFIGURATION SUMMARY ==========")

for label, (R_min, R_max, C_min, C_max) in conditions.items():

    print(f"\n{label}:")
    print(f"Resistance: {R_min} - {R_max} Ohms")
    print(f"Capacitance: {C_min * 1e6} - {C_max * 1e6} uF")


print("\n========== DATASET SETTINGS ==========")

print("Voltage noise standard deviation:", voltage_noise_std, "V")
print("Current noise standard deviation:", current_noise_std, "A")
print("Samples per condition:", samples_per_condition)

print("Total number of samples:", samples_per_condition * len(conditions))


# Initialize dataset
dataset = []

# Define the time array
Vin = 5
t = np.linspace(0, 5, 500)


# Generate circuit simulations for each condition
for label, (R_min, R_max, C_min, C_max) in conditions.items():

    print(f"\nGenerating data for: {label}")

    for i in range(samples_per_condition):

        # Randomly select resistance and capacitance
        R = np.random.uniform(R_min, R_max)
        C = np.random.uniform(C_min, C_max)

        # Calculate time constant
        tau = R * C

        # Simulate ideal voltage and current
        Vc_ideal = Vin * (1 - np.exp(-t / tau))
        I_ideal = (Vin / R) * np.exp(-t / tau)

        # Generate measurement noise
        voltage_noise = np.random.normal(0, voltage_noise_std, 500)
        current_noise = np.random.normal(0, current_noise_std, 500)

        # Add noise to measurements
        Vc = Vc_ideal + voltage_noise
        I = I_ideal + current_noise

        # Store voltage and current measurements
        row = list(Vc) + list(I)

        # Store the corresponding condition label
        row.append(label)

        # Add this simulation to the dataset
        dataset.append(row)

print("\nAll circuit simulations completed!")
print("Total simulations:", len(dataset))

# --------------------------------------------------------------

# Create column names
columns = [f"Vc_{i}" for i in range(500)]
columns += [f"I_{i}" for i in range(500)]
columns.append("Label")

# Convert dataset into a DataFrame
df = pd.DataFrame(dataset, columns=columns)

# Display dataset information
print("\n========== DATASET INFORMATION ==========")

print("Dataset shape:", df.shape)

print("\nNumber of samples per condition:")
print(df["Label"].value_counts()) # counts how many times each condition (label) appears in our dataset

# Save dataset as CSV
df.to_csv("interactive_rc_dataset.csv", index=False)

print("\nDataset saved successfully!")
