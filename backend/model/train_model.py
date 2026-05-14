import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(BASE_DIR, "../data/hotel_prices.csv")

# Load dataset
df = pd.read_csv(csv_path)

# Encoders
room_encoder = LabelEncoder()
season_encoder = LabelEncoder()

df["room_type"] = room_encoder.fit_transform(df["room_type"])
df["season"] = season_encoder.fit_transform(df["season"])

# Features and target
X = df[["room_type", "season", "guests"]]
y = df["price"]

# Train model
model = RandomForestRegressor()
model.fit(X, y)

# Save model
joblib.dump(model, os.path.join(BASE_DIR, "hotel_pricing_model.pkl"))

# Save encoders
joblib.dump(
    {
        "room_encoder": room_encoder,
        "season_encoder": season_encoder
    },
    os.path.join(BASE_DIR, "encoder.pkl")
)

print("✅ Model trained successfully")
