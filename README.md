# House Price Prediction System

## 🏠 Project Overview

The **House Price Prediction System** is a Machine Learning project that predicts the price of a house based on various features such as area, location, number of rooms, property age, and available amenities. The project demonstrates the complete machine learning workflow, from data preprocessing to model evaluation.

---

## 🎯 Objective

The objective of this project is to build a regression model that accurately predicts house prices using historical housing data. The model helps buyers, sellers, and real estate agencies estimate property values based on key characteristics.

---

## ✨ Features

* Data preprocessing and cleaning
* Handling missing values and duplicates
* Feature engineering and encoding
* Exploratory Data Analysis (EDA)
* Training multiple regression models
* Model evaluation using standard metrics
* Predicting house prices for new data

---

## 🛠️ Technologies Used

* Python 3.x
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Jupyter Notebook

---

## 📂 Project Structure

```text
House-Price-Prediction/
│
├── data/
│   └── house_data.csv
│
├── notebooks/
│   └── House_Price_Prediction.ipynb
│
├── models/
│   └── trained_model.pkl
│
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── train_model.py
│   └── predict.py
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

## 📊 Dataset

The dataset contains information about different houses and their selling prices.

### Sample Features

| Feature   | Description                 |
| --------- | --------------------------- |
| Area      | Size of the house (sq. ft.) |
| Location  | Area or locality            |
| Bedrooms  | Number of bedrooms          |
| Bathrooms | Number of bathrooms         |
| Age       | Age of the property         |
| Parking   | Parking availability        |
| Price     | Target variable             |

---

## ⚙️ Machine Learning Workflow

### 1. Data Cleaning

* Handle missing values
* Remove duplicate records
* Detect and remove outliers
* Standardize data formats

### 2. Feature Engineering

* Encode categorical variables
* Scale numerical features
* Create additional useful features if required

### 3. Model Training

Regression algorithms used:

* Linear Regression
* Decision Tree Regressor
* Random Forest Regressor
* Gradient Boosting Regressor

### 4. Model Evaluation

Performance is measured using:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/House-Price-Prediction.git
```

Navigate to the project folder:

```bash
cd House-Price-Prediction
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the training script:

```bash
python train_model.py
```

Run prediction:

```bash
python predict.py
```

Or open the notebook:

```bash
jupyter notebook
```

---

## 📈 Example

### Input

```text
Area: 1800 sq.ft
Bedrooms: 4
Bathrooms: 3
Age: 5 years
Location: Downtown
Parking: Yes
```

### Output

```text
Predicted House Price: $425,000
```

---

## 📌 Future Improvements

* Deploy the model using Flask or Streamlit
* Add hyperparameter tuning
* Integrate real-time housing datasets
* Improve prediction accuracy using XGBoost
* Build an interactive web interface
