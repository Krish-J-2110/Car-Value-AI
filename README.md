# 🚗 CarValue AI - Used Car Price Prediction System

## 👤 Participant Details

**Name:** Krish J
**MUID:** Krish@mulearn

---

# 📌 Project Overview

CarValue AI is a Machine Learning-powered web application that predicts the selling price of used cars based on various vehicle features.

The project takes user-provided vehicle details such as brand, age, kilometers driven, fuel type, transmission, engine specifications, and other parameters to generate an estimated resale price instantly.

This application demonstrates the complete Machine Learning workflow, from data preprocessing and model training to real-world deployment using an interactive web interface.

---

# 🎯 Objective

The main objective of this project is to:

* Build a Machine Learning regression model for used car price prediction.
* Deploy the trained model as an interactive web application.
* Allow users to generate real-time predictions through a simple interface.
* Understand the process of converting an ML model into a production-ready application.

---

# 📂 Dataset

**Dataset:** CarDekho Used Car Dataset

The dataset contains information about used vehicles including:

* Brand
* Vehicle age
* Kilometers driven
* Seller type
* Fuel type
* Transmission type
* Mileage
* Engine capacity
* Maximum power
* Number of seats
* Selling price

**Target Variable:**

```
selling_price
```

---

# 🤖 Machine Learning Approach

## Data Processing

The following preprocessing steps were performed:

* Removed unnecessary columns.
* Handled categorical variables using One-Hot Encoding.
* Prepared numerical and categorical features.
* Built a complete preprocessing pipeline.

## Model Used

**Algorithm:**

Random Forest Regressor

The model was selected because it provides strong performance for regression problems and can capture complex relationships between vehicle features and prices.

---

# 🔄 Project Workflow

```
Dataset
   ↓
Data Cleaning
   ↓
Feature Engineering
   ↓
Categorical Encoding
   ↓
Model Training
   ↓
Model Saving (.pkl)
   ↓
Streamlit Web Application
   ↓
Real-Time Prediction
```

---

# 🌐 Deployment Approach

The trained Machine Learning model was saved using Pickle and integrated into a Streamlit application.

The application accepts user inputs and passes them through the same preprocessing pipeline used during training.

**Deployment Platform:**

Streamlit Community Cloud

---

# 🖥️ Application Features

The web application allows users to enter:

* Car brand
* Vehicle age
* Kilometers driven
* Seller type
* Fuel type
* Transmission type
* Mileage
* Engine capacity
* Maximum power
* Number of seats

The application then provides:

* Estimated used car selling price

---

# 📊 Key Observations

* Machine Learning models can be transformed into practical applications through deployment.
* Feature preprocessing consistency is important between training and production.
* Interactive ML applications make predictions accessible to non-technical users.
* Ensemble models like Random Forest perform well on structured datasets.

---

# ⚠️ Challenges Faced

* Cleaning and preparing real-world vehicle data.
* Handling categorical features during model training.
* Ensuring the Streamlit inputs matched the model training features.
* Saving and loading the trained pipeline correctly.
* Deploying the application with required dependencies.

---

# 🚀 Future Improvements

Future enhancements planned:

* Add more advanced models and compare performance.
* Include prediction confidence/range.
* Add more detailed vehicle information.
* Improve UI design with better visuals.
* Deploy with scalable cloud infrastructure.
* Add model monitoring for real-world usage.

---

# 📁 Project Structure

```
Car-Value-AI
│
├── app.py
├── car_price_model.pkl
├── requirements.txt
├── README.md
│
├── data
│   └── cardekho.csv
│
└── notebooks
    └── model_training.ipynb
```

---

# 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

---

# 🔗 Deployment Link

# 🚗 CarValue AI - Used Car Price Prediction System

## 👤 Participant Details

**Name:** Krish J
**MUID:** Krish@mulearn

---

# 📌 Project Overview

CarValue AI is a Machine Learning-powered web application that predicts the selling price of used cars based on various vehicle features.

The project takes user-provided vehicle details such as brand, age, kilometers driven, fuel type, transmission, engine specifications, and other parameters to generate an estimated resale price instantly.

This application demonstrates the complete Machine Learning workflow, from data preprocessing and model training to real-world deployment using an interactive web interface.

---

# 🎯 Objective

The main objective of this project is to:

* Build a Machine Learning regression model for used car price prediction.
* Deploy the trained model as an interactive web application.
* Allow users to generate real-time predictions through a simple interface.
* Understand the process of converting an ML model into a production-ready application.

---

# 📂 Dataset

**Dataset:** CarDekho Used Car Dataset

The dataset contains information about used vehicles including:

* Brand
* Vehicle age
* Kilometers driven
* Seller type
* Fuel type
* Transmission type
* Mileage
* Engine capacity
* Maximum power
* Number of seats
* Selling price

**Target Variable:**

```
selling_price
```

---

# 🤖 Machine Learning Approach

## Data Processing

The following preprocessing steps were performed:

* Removed unnecessary columns.
* Handled categorical variables using One-Hot Encoding.
* Prepared numerical and categorical features.
* Built a complete preprocessing pipeline.

## Model Used

**Algorithm:**

Random Forest Regressor

The model was selected because it provides strong performance for regression problems and can capture complex relationships between vehicle features and prices.

---

# 🔄 Project Workflow

```
Dataset
   ↓
Data Cleaning
   ↓
Feature Engineering
   ↓
Categorical Encoding
   ↓
Model Training
   ↓
Model Saving (.pkl)
   ↓
Streamlit Web Application
   ↓
Real-Time Prediction
```

---

# 🌐 Deployment Approach

The trained Machine Learning model was saved using Pickle and integrated into a Streamlit application.

The application accepts user inputs and passes them through the same preprocessing pipeline used during training.

**Deployment Platform:**

Streamlit Community Cloud

---

# 🖥️ Application Features

The web application allows users to enter:

* Car brand
* Vehicle age
* Kilometers driven
* Seller type
* Fuel type
* Transmission type
* Mileage
* Engine capacity
* Maximum power
* Number of seats

The application then provides:

* Estimated used car selling price

---

# 📊 Key Observations

* Machine Learning models can be transformed into practical applications through deployment.
* Feature preprocessing consistency is important between training and production.
* Interactive ML applications make predictions accessible to non-technical users.
* Ensemble models like Random Forest perform well on structured datasets.

---

# ⚠️ Challenges Faced

* Cleaning and preparing real-world vehicle data.
* Handling categorical features during model training.
* Ensuring the Streamlit inputs matched the model training features.
* Saving and loading the trained pipeline correctly.
* Deploying the application with required dependencies.

---

# 🚀 Future Improvements

Future enhancements planned:

* Add more advanced models and compare performance.
* Include prediction confidence/range.
* Add more detailed vehicle information.
* Improve UI design with better visuals.
* Deploy with scalable cloud infrastructure.
* Add model monitoring for real-world usage.

---

# 📁 Project Structure

```
Car-Value-AI
│
├── app.py
├── car_price_model.pkl
├── requirements.txt
├── README.md
│
├── data
│   └── cardekho.csv
│
└── notebooks
    └── model_training.ipynb
```

---

# 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

---

# 🔗 Deployment Link

# 🚗 CarValue AI - Used Car Price Prediction System

## 👤 Participant Details

**Name:** Krish J
**MUID:** Krish@mulearn

---

# 📌 Project Overview

CarValue AI is a Machine Learning-powered web application that predicts the selling price of used cars based on various vehicle features.

The project takes user-provided vehicle details such as brand, age, kilometers driven, fuel type, transmission, engine specifications, and other parameters to generate an estimated resale price instantly.

This application demonstrates the complete Machine Learning workflow, from data preprocessing and model training to real-world deployment using an interactive web interface.

---

# 🎯 Objective

The main objective of this project is to:

* Build a Machine Learning regression model for used car price prediction.
* Deploy the trained model as an interactive web application.
* Allow users to generate real-time predictions through a simple interface.
* Understand the process of converting an ML model into a production-ready application.

---

# 📂 Dataset

**Dataset:** CarDekho Used Car Dataset

The dataset contains information about used vehicles including:

* Brand
* Vehicle age
* Kilometers driven
* Seller type
* Fuel type
* Transmission type
* Mileage
* Engine capacity
* Maximum power
* Number of seats
* Selling price

**Target Variable:**

```
selling_price
```

---

# 🤖 Machine Learning Approach

## Data Processing

The following preprocessing steps were performed:

* Removed unnecessary columns.
* Handled categorical variables using One-Hot Encoding.
* Prepared numerical and categorical features.
* Built a complete preprocessing pipeline.

## Model Used

**Algorithm:**

Random Forest Regressor

The model was selected because it provides strong performance for regression problems and can capture complex relationships between vehicle features and prices.

---

# 🔄 Project Workflow

```
Dataset
   ↓
Data Cleaning
   ↓
Feature Engineering
   ↓
Categorical Encoding
   ↓
Model Training
   ↓
Model Saving (.pkl)
   ↓
Streamlit Web Application
   ↓
Real-Time Prediction
```

---

# 🌐 Deployment Approach

The trained Machine Learning model was saved using Pickle and integrated into a Streamlit application.

The application accepts user inputs and passes them through the same preprocessing pipeline used during training.

**Deployment Platform:**

Streamlit Community Cloud

---

# 🖥️ Application Features

The web application allows users to enter:

* Car brand
* Vehicle age
* Kilometers driven
* Seller type
* Fuel type
* Transmission type
* Mileage
* Engine capacity
* Maximum power
* Number of seats

The application then provides:

* Estimated used car selling price

---

# 📊 Key Observations

* Machine Learning models can be transformed into practical applications through deployment.
* Feature preprocessing consistency is important between training and production.
* Interactive ML applications make predictions accessible to non-technical users.
* Ensemble models like Random Forest perform well on structured datasets.

---

# ⚠️ Challenges Faced

* Cleaning and preparing real-world vehicle data.
* Handling categorical features during model training.
* Ensuring the Streamlit inputs matched the model training features.
* Saving and loading the trained pipeline correctly.
* Deploying the application with required dependencies.

---

# 🚀 Future Improvements

Future enhancements planned:

* Add more advanced models and compare performance.
* Include prediction confidence/range.
* Add more detailed vehicle information.
* Improve UI design with better visuals.
* Deploy with scalable cloud infrastructure.
* Add model monitoring for real-world usage.

---

# 📁 Project Structure

```
Car-Value-AI
│
├── app.py
├── car_price_model.pkl
├── requirements.txt
├── README.md
│
├── data
│   └── cardekho.csv
│
└── notebooks
    └── model_training.ipynb
```

---

# 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Pickle

---

# 🔗 Deployment Link

http://192.168.1.4:8501

---

# 🔗 GitHub Repository

https://github.com/Krish-J-2110/Car-Value-AI.git


---
