from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)


diabetes_data = joblib.load("models/diabetes_model.pkl")
heart_data = joblib.load("models/heart_model.pkl")
liver_data = joblib.load("models/liver_model.pkl")
kidney_data = joblib.load("models/kidney_model.pkl")


models = {
    "diabetes": diabetes_data,
    "heart": heart_data,
    "liver": liver_data,
    "kidney": kidney_data
}


disease_titles = {
    "diabetes": "Diabetes",
    "heart": "Heart Disease",
    "liver": "Liver Disease",
    "kidney": "Kidney Disease"
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict/<disease>")
def predict(disease):

    if disease not in models:
        return "Disease not found"

    model_data = models[disease]

    features = model_data["features"]

    encoders = model_data.get("encoders", {})

    if disease == "liver":
        encoders = {
            "Gender": model_data["gender_encoder"]
        }

    return render_template(
        "predict.html",
        disease=disease,
        disease_title=disease_titles[disease],
        features=features,
        encoders=encoders
    )


@app.route("/result/<disease>", methods=["POST"])
def result(disease):

    if disease not in models:
        return "Disease not found"

    model_data = models[disease]

    model = model_data["model"]

    features = model_data["features"]

    encoders = model_data.get("encoders", {})

    values = []

    for feature in features:

        value = request.form.get(feature)

        if disease == "liver" and feature == "Gender":
            # The liver model was trained with the dataset's numeric gender
            # values (0 = Female, 1 = Male).
            value = float(value)

        elif feature in encoders:

            encoder = encoders[feature]

            value = encoder.transform([value])[0]

        else:

            value = float(value)

        values.append(value)


    user_data = np.array(values).reshape(1, -1)

    prediction = model.predict(user_data)[0]


    if prediction == 1:

        risk = "High Risk"

        risk_class = "high-risk"

        message = (
            "The machine learning model detected a possible "
            "risk of this disease based on the values you provided."
        )

        consult_doctor = True

        consult_message = (
            "⚠️ Please consult a qualified doctor or healthcare professional "
            "as soon as possible for a proper medical evaluation and diagnosis. "
            "Do not rely solely on this prediction for any health decisions."
        )

    else:

        risk = "Low Risk"

        risk_class = "low-risk"

        message = (
            "The machine learning model detected a lower disease "
            "risk based on the entered values. Maintain a healthy "
            "lifestyle and continue regular health checkups."
        )

        consult_doctor = False

        consult_message = (
            "✅ While your results suggest a lower risk, it is still "
            "a good idea to visit your doctor for routine checkups, "
            "especially if you experience any unusual symptoms."
        )


    return render_template(
        "result.html",
        disease=disease,
        disease_title=disease_titles[disease],
        risk=risk,
        risk_class=risk_class,
        message=message,
        consult_doctor=consult_doctor,
        consult_message=consult_message
    )


if __name__ == "__main__":
    app.run(debug=True)
