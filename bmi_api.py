"""
bmi_api.py
A minimal local REST API for BMI calculation.

Run it with:  python bmi_api.py
It listens on http://localhost:5000/bmi

Example request:
  GET http://localhost:5000/bmi?weight=70&height=175

Example response:
  {
    "weight_kg": 70,
    "height_cm": 175,
    "bmi": 22.86,
    "category": "Normal weight"
  }

In UiPath, use the HTTP Request activity:
  Method: GET
  Endpoint: http://localhost:5000/bmi?weight=[row("Weight (kg)").ToString]&height=[row("Height (cm)").ToString]
  Then deserialize the response with "Deserialize JSON" and read the "bmi" field.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)


def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 23:
        return "Normal weight"
    elif bmi < 27.5:
        return "Overweight"
    else:
        return "Obese"


@app.route("/bmi", methods=["GET"])
def calculate_bmi():
    try:
        weight = float(request.args.get("weight"))
        height_cm = float(request.args.get("height"))
    except (TypeError, ValueError):
        return jsonify({"error": "Please provide numeric 'weight' (kg) and 'height' (cm) query parameters."}), 400

    if height_cm <= 0 or weight <= 0:
        return jsonify({"error": "Height and weight must be positive numbers."}), 400

    height_m = height_cm / 100
    bmi = round(weight / (height_m ** 2), 2)

    return jsonify({
        "weight_kg": weight,
        "height_cm": height_cm,
        "bmi": bmi,
        "category": bmi_category(bmi)
    })


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
