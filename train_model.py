"""
Train (or retrain) the Logistic Regression model and save it as
model/cancerprediction.joblib
"""
import os
import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "DATA", "cancer_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model", "cancerprediction.joblib")

os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

data = pd.read_csv(DATA_PATH)
data["cancer"] = data["diagnosis"].map({"M": 1, "B": 0})

X = data[["radius_mean", "texture_mean", "perimeter_mean"]]
y = data["cancer"]

model = LogisticRegression(max_iter=1000)
model.fit(X, y)

joblib.dump(model, MODEL_PATH)
print(f"Model trained and saved at: {MODEL_PATH}")
print(f"Features used: radius_mean, texture_mean, perimeter_mean")
print(f"Classes: 0 = No Cancer (Benign), 1 = Cancer (Malignant)")
