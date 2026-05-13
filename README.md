# **Iris Flower Classification**



This project is a Machine Learning web application that classifies Iris flowers into different species using flower measurements.



The application predicts whether the flower is:



* Iris-setosa
* Iris-versicolor
* Iris-virginica



based on:

1. Sepal Length
2. Sepal Width
3. Petal Length
4. Petal Width



**Project Overview**



The project uses the Iris dataset and a Machine Learning classification algorithm to predict flower species accurately.



A Streamlit frontend is used to provide an interactive user interface where users can enter flower measurements and get predictions instantly.



**Technologies Used**



Python

Pandas

NumPy

Scikit-learn

Matplotlib

Seaborn

Streamlit



**Machine Learning Workflow**



1\. Data Collection

2\. Data Preprocessing

3\. Feature Scaling

4\. Train-Test Split

5\. Model Training

6\. Model Evaluation

7\. Prediction System

8\. Frontend Integration



**Dataset Information**



The dataset contains measurements of Iris flowers.



Features:

1. &#x20;SepalLengthCm
2. &#x20;SepalWidthCm
3. &#x20;PetalLengthCm
4. &#x20;PetalWidthCm



Target:

&#x20;Species



**Model Used**



K-Nearest Neighbors (KNN) Classifier



The model is trained using Scikit-learn.



&#x20;Model Accuracy



The model achieves approximately:



96% - 100% accuracy





depending on train-test split.







**Project Structure**



iris-flower-classification/

│

├── app.py

├── Iris.csv

├── iris\_model.pkl

├── scaler.pkl

├── encoder.pkl

├── requirements.txt

└── README.md





**How to Run the Project**



Step 1: Install Required Libraries



bash

pip install -r requirements.txt



Step 2: Run Streamlit Application



bash

streamlit run app.py

&#x20;Step 3: Open Browser



Open:



http://localhost:8501





**Application Features**



User-friendly interface

Real-time prediction

Machine Learning integration

Accurate flower classification

Interactive frontend using Streamlit



**Sample Prediction**



Input:





Sepal Length = 5.1

Sepal Width = 3.5

Petal Length = 1.4

Petal Width = 0.2





Output:



Predicted Flower Species:

Iris-setosa





&#x20;Future Improvements



&#x20;Add flower images

&#x20;Deploy online

&#x20;Add multiple ML models

&#x20;Improve UI design

&#x20;Add prediction confidence score







**Conclusion**



Developed as a Machine Learning classification project using Python and Streamlit.

