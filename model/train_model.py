import pandas as pd
import joblib

from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

#Load Dataset
data = pd.read_csv("data/edtech_student_course_purchase_dataset.csv")

#Display first 5 rows
print("Dataset Preview:")
print(data.head())
print("\n")

#Explore the dataset
print("Dataset Shape:", data.shape)
print("\n")

print("Columns:", data.columns)
print("\n")

print("Missing Values:", data.isnull().sum())
print("\n")

print("Target distribution:", data["purchased_course"].value_counts())
print("\n")

#Separate features and target
X = data.drop("purchased_course", axis = 1)
y = data["purchased_course"]

#Split dataset
x_train, x_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size = 0.2,
    random_state = 42
)

print("x_train shape:", x_train.shape)
print("x_test shape:", x_test.shape)
print("y_train shape:", y_train.shape)
print("y_test shape:", y_test.shape)
print("\n")

#Create Machine learning Models
models = {
    "Logistic Regression": LogisticRegression(),
    "Decision Tree": DecisionTreeClassifier(),
    "Random Forest": RandomForestClassifier()
}

#Store accuracy results
results = {}

#Train and Evaluate Models
for name, model in models.items():

    #Train
    model.fit(x_train, y_train)

    #Predict
    predictions = model.predict(x_test)

    #Accuracy
    accuracy = accuracy_score(y_test, predictions)

    results[name] = accuracy

    print(f"{name} Accuracy: {accuracy}")

#Select Best Model
best_model_name = max(results, key=results.get)
best_accuracy = results[best_model_name]

print("\nBest Model:", best_model_name)
print("Best Accuracy:", best_accuracy)

#Get best model Object
best_model = models[best_model_name]

#Save best model
joblib.dump(best_model, "saved_model/course_purchase_model.pkl")

print("\nBest model saved successfully!")

