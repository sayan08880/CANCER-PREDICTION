import os
from flask import Flask, render_template, request, redirect, url_for
import joblib
import pandas as pd

app = Flask(__name__)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "cancerprediction.joblib")

# Load model once at startup
try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    model = None
    print(f"Warning: Could not load model: {e}")


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return render_template(
            "result.html",
            error="Model not loaded. Please ensure model/cancerprediction.joblib exists.",
        )

    try:
        radius_mean = float(request.form.get("radius_mean", "").strip())
        texture_mean = float(request.form.get("texture_mean", "").strip())
        perimeter_mean = float(request.form.get("perimeter_mean", "").strip())
    except (TypeError, ValueError):
        return render_template(
            "result.html",
            error="Please enter valid numeric values for all fields.",
        )

    features = pd.DataFrame(
        [
            {
                "radius_mean": radius_mean,
                "texture_mean": texture_mean,
                "perimeter_mean": perimeter_mean,
            }
        ]
    )

    try:
        prediction = int(model.predict(features)[0])
    except Exception as e:
        return render_template(
            "result.html",
            error=f"Prediction failed: {e}",
        )

    # 1 = Cancer Detected, 0 = No Cancer
    has_cancer = prediction == 1
    return render_template(
        "result.html",
        has_cancer=has_cancer,
        radius_mean=radius_mean,
        texture_mean=texture_mean,
        perimeter_mean=perimeter_mean,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
