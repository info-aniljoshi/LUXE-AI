from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import os

#  Flask app

app = Flask(__name__)

# enable frontend communication
CORS(app)

# Base dir
BASE_DIR= os.path.dirname(os.path.abspath(__file__))

# load trained model
model_path = os.path.join(BASE_DIR, "model/hotel_pricing_model.pkl")
encoder_path = os.path.join(BASE_DIR, "model/encoder.pkl")

model = joblib.load(model_path)
encoders = joblib.load(encoder_path)

room_encoder = encoders["room_encoder"]
season_encoder = encoders["season_encoder"]

# Home route
@app.route("/")
def home():
    return "ai backend is running"

#  Prediction route
@app.route("/predict", methods=["POST"])

def predict():

    # receive JSON data

    data = request.json

    room = data["room"]
    season = data["season"]
    guests = int(data["guests"])


    #  encode text values

    room_encoded = room_encoder.transform([room])[0]
    season_encoded = season_encoder.transform([season])[0]

    # prepare features 
    features = np.array([[room_encoded, season_encoded, guests]])


    # Predict
    prediction = model.predict(features)[0]

    return jsonify({
        "predicted_price": round(prediction, 2)
    })

# run server

if __name__ =="__main__":
    app.run(debug=True)