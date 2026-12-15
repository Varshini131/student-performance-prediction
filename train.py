
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Step 1: Read dataset
data = pd.read_csv("data/students.csv")

# Step 2: Separate input and output
X = data[["study_hours"]]
Y = data["exam_score"]

# Step 3: Split the dataset
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

# Step 4: Create the model
model = LinearRegression()

# Step 5: Train the model
model.fit(X_train, Y_train)

print("Model training completed!")

# Step 6: Display learned values
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
