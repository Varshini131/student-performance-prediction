
import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("data/students.csv")

# Prepare input and output
X = data[["study_hours"]]
Y = data["exam_score"]

# Create and train model
model = LinearRegression()
model.fit(X, Y)

# Give new input
new_student = pd.DataFrame({"study_hours": [8.5]})

# Predict score
prediction = model.predict(new_student)

print("Study Hours:", 8.5)
print("Predicted Exam Score:", prediction[0])
