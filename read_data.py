
# import pandas as pd

# data = pd.read_csv("data/students.csv")

# print("First 5 students:")
# print(data.head())

# print("\nDataset information:")
# print(data.info())

# print("\nStatistical summary:")
# print(data.describe())



import pandas as pd

from sklearn.model_selection import train_test_split

# Read dataset
data = pd.read_csv("data/students.csv")

# Separate features and labels
X = data[["study_hours"]]
Y = data["exam_score"]

# Split dataset
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

print("Training inputs:")
print(X_train)

print("\nTesting inputs:")
print(X_test)

print("\nTraining labels:")
print(Y_train)

print("\nTesting labels:")
print(Y_test)
