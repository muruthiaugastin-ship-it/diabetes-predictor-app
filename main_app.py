from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("diabetes_app_new.pkl")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    pregnancies = int(request.form["pregnancies"])
    glucose = int(request.form["glucose"])
    blood_pressure = int(request.form["blood_pressure"])
    bmi = float(request.form["bmi"])
    skin_thickness = int(request.form["skin_thickness"])
    insulin = int(request.form["insulin"])
    diabetes_pedigree = float(request.form["diabetes_pedigree"])
    age = int(request.form["age"])

    input_data = pd.DataFrame([[pregnancies,glucose,blood_pressure,skin_thickness,insulin,bmi,diabetes_pedigree,age]],
        columns=['Pregnancies','Glucose','BloodPressure','SkinThickness','Insulin','BMI','DiabetesPedigreeFunction','Age'])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        result = "Positive for Diabetes"
        message = "The patient has a high probability of Diabetes."
    else:
        result = "Negative for Diabetes"
        message = "The patient is unlikely to have Diabetes."

    return render_template("result.html", prediction=result, message=message)


if __name__ == "__main__":
    app.run(debug=True)