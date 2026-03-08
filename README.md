# 🎓 Student Course Purchase Prediction using Machine Learning

## 📌 Project Overview

Online learning platforms receive thousands of student visits every day.
But **not every student who visits the platform actually purchases a course**.

This project builds a **Machine Learning system** that predicts whether a student is **likely to purchase a course** based on their learning activity.

The goal is to help **EdTech companies**:

* identify potential customers
* improve marketing strategies
* recommend courses to the right students

This project was built as part of my **Machine Learning internship task**.


# 🚀 Live Idea of the Application

A user enters student activity data such as:

* Age
* Study hours per week
* Previous courses completed
* Platform visits per month
* Assignment completion rate

The model then predicts:

✅ **Likely to Purchase Course**
❌ **Unlikely to Purchase Course**

The prediction is displayed through a **Streamlit web interface**.


# 🧠 Machine Learning Approach

This project compares multiple ML models to find the best one.

Models used:

* Logistic Regression
* Decision Tree
* Random Forest
The best model is saved and used in the prediction app.


# 📊 Dataset Features

The dataset contains student engagement data.

| Feature                    | Description                       |
| -------------------------- | --------------------------------- |
| Age                        | Student age                       |
| Study Hours Per Week       | Time spent learning               |
| Previous Courses Completed | Courses already finished          |
| Platform Visits Per Month  | Engagement level                  |
| Assignment Completion Rate | Learning consistency              |
| Purchased Course           | Target variable (0 = No, 1 = Yes) |

Dataset Size:

* **500 students**
* **6 columns**
  

# ⚙️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Joblib
  

# 📈 Example Prediction

Input:
Age: 22
Study Hours: 14
Courses Completed: 3
Platform Visits: 20
Assignment Completion: 85

Output:
Prediction: Student Likely to Purchase Course

# 💡 What I Learned From This Project

Through this project I learned how to:

* perform **data exploration**
* split data using **train-test split**
* train **multiple machine learning models**
* compare model performance
* **save trained models**
* build a **Streamlit ML web application**
* deploy a **real-world prediction system**


# 🎯 Future Improvements

Possible enhancements:

* add more features to dataset
* use advanced models (XGBoost, Gradient Boosting)
* deploy the app to **Streamlit Cloud**
* add **visual dashboards**
* build an **API version of the model**


# 👨‍💻 Author

**Sonu SG**

Computer Science Student
Interested in **Machine Learning, Data Science, and AI systems**

