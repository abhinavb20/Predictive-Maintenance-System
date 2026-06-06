# Predictive Maintenance System

A Machine Learning-based web application that predicts machine failures using operational sensor data. The system helps industries reduce downtime, improve maintenance planning, and enhance equipment reliability.

## Features

* Machine Failure Prediction
* Random Forest Classifier
* Interactive Streamlit Interface
* Real-Time Predictions
* Data Visualization and Analysis

## Technologies Used

* Python
* Pandas
* Scikit-Learn
* Streamlit
* Seaborn
* Matplotlib
* Joblib

## Dataset Features

* Type
* Air Temperature [K]
* Process Temperature [K]
* Rotational Speed [rpm]
* Torque [Nm]
* Tool Wear [min]

## Model Performance

| Model         | Accuracy |
| ------------- | -------- |
| Decision Tree | 97%      |
| Random Forest | 98%      |

Random Forest was selected for deployment due to its superior performance.

## Installation

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Project Structure

```text
├── app.py
├── predictive_maintenance.csv
├── random_forest_model.pkl
├── scaler.pkl
├── requirements.txt
└── README.md
```

## Author

**Abhinav B**

BCA Graduate    -  2026
