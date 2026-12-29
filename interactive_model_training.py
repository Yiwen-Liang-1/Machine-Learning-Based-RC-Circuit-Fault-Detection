# Train the random forest:
# Step 1: train using 80% samples and test using 20% samples to evaluate accuracy
# Step 2: retrain using 100% samples and save the trained model in joblib

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

import matplotlib.pyplot as plt

# Load the interactive dataset
df = pd.read_csv("interactive_rc_dataset.csv")

# Separate input features and target labels
X = df.drop("Label", axis=1)
y = df["Label"]

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2, # reserve 20% data for testing
    random_state=42, # fix random seeds
    stratify=y # tells python to look at the labels in y and preserve their proportions when splitting the dataset to ensure we have same number of samples for each label
)

# Create and train the Random Forest model
model = RandomForestClassifier(
    n_estimators=100, # Build 100 decision trees
    random_state=42
)

model.fit(X_train, y_train) #(questions, answers)

# Use the trained model to predict the testing data
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Model training completed!")
print("Accuracy:", accuracy * 100, "%")

# Generate confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=model.classes_)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

display.plot(cmap="Blues", xticks_rotation=45)

plt.title("Interactive RC Circuit Fault Detection")
plt.tight_layout()
plt.show()


# import joblib library (allows saving trained machine learning model into a file so that it can be used later without training it again)
import joblib 

# ==========================================
# TRAIN FINAL MODEL USING ALL DATA
# ==========================================

print("\nTraining final model using all samples...")

# Create a new Random Forest classifier
final_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train using the entire dataset
final_model.fit(X, y)

print("Final model training completed!")

# ==========================================
# SAVE THE FINAL MODEL
# ==========================================

joblib.dump(final_model, "rc_fault_model.pkl")

print("Final model saved successfully!")
