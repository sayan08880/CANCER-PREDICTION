# Cancer Prediction (Flask)

Machine Learning web app that predicts cancer risk from three medical measurements using a Logistic Regression model.

**PHP backend has been replaced with Python Flask.** The trained model is saved as `model/cancerprediction.joblib`.

---

## Features

- Clean web form for Radius Mean, Texture Mean, Perimeter Mean
- Logistic Regression prediction (1 = Cancer, 0 = No Cancer)
- Result page with status message and image
- Ready for local run and deployment on **Render** via GitHub

---

## Project Structure

```text
cancer-prediction-flask/
├── app.py                 # Flask application (main entry)
├── train_model.py         # Train / retrain the model
├── requirements.txt
├── Procfile               # For Render / Heroku-style deploy
├── runtime.txt
├── model/
│   └── cancerprediction.joblib
├── DATA/
│   └── cancer_data.csv
├── static/
│   ├── css/custom.css
│   └── images/
│       ├── d.jpg          # Cancer detected image
│       └── h.jpg          # Healthy / no cancer image
└── templates/
    ├── index.html
    └── result.html
```

---

## Model

- **File:** `model/cancerprediction.joblib`
- **Algorithm:** Logistic Regression (scikit-learn)
- **Features:** `radius_mean`, `texture_mean`, `perimeter_mean`
- **Target:** 1 = Malignant (Cancer), 0 = Benign (No Cancer)

To retrain:

```bash
python train_model.py
```

---

## Local Setup

```bash
# 1. Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) Retrain model
python train_model.py

# 4. Run the app
python app.py
```

Open: **http://127.0.0.1:5000**

Or with Gunicorn:

```bash
gunicorn app:app --bind 0.0.0.0:5000
```

---

## Deploy to Render (from GitHub)

1. Push this folder to a GitHub repository.
2. Go to [Render](https://render.com) → **New** → **Web Service**.
3. Connect the repository.
4. Settings:
   - **Runtime:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
5. Deploy. Render will set the `PORT` environment variable automatically.

No extra environment variables are required for the basic app.

---

## Example Inputs

| radius_mean | texture_mean | perimeter_mean | Typical result |
|-------------|--------------|----------------|----------------|
| 17.99       | 10.38        | 122.8          | Cancer         |
| 13.54       | 14.36        | 87.46          | No Cancer      |

---

## Tech Stack

- **Backend:** Flask
- **ML:** scikit-learn, joblib, pandas, numpy
- **Frontend:** HTML + CSS (same styling as original)
- **Server:** Gunicorn (production)

---

## Notes

- This is a demo / educational project. It is **not** a medical diagnostic tool.
- Always consult qualified medical professionals for health decisions.
