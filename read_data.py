
# import pandas as pd

# data = pd.read_csv("data/students.csv")

# print("First 5 students:")
# print(data.head())

# print("\nDataset information:")
# print(data.info())

# print("\nStatistical summary:")
# print(data.describe())


 
import pandas as pd

# Read dataset
data = pd.read_csv("data/students.csv")

# Separate input and output
X = data[["study_hours"]]
Y = data["exam_score"]

print("Input features (X):")
print(X)

print("\nOutput labels (Y):")
print(Y)
