
import joblib
import pandas as pd

from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel

# FastAPI Application
app = FastAPI(
    title="Mental Health Score Prediction API",
    description="ML-based Mental Health Score Prediction",
    version="1.0"
)

# Project Paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "Mental_Health_Model.pkl"
DATASET_PATH = BASE_DIR / "dataset" / "Student Social Media And Mental Health Impact.csv"

# Load Model
model = joblib.load(MODEL_PATH)

# Load Dataset
df = pd.read_csv(DATASET_PATH)

# Remove Duplicates
df = df.drop_duplicates()

# Top Countries from Dataset
top_countries = df["Country"].value_counts().index[:10].tolist()


# Input Data
class MentalHealthInput(BaseModel):
    Age: int
    Gender: str
    Country: str
    Academic_Level: str
    Most_Used_Platform: str
    Purpose_Of_Use: str
    Avg_Daily_Usage_Hours: float
    Daily_Unlocks: int
    Study_Hours: float
    Physical_Activity_Hours: float
    Sleep_Hours_Per_Night: float
    Stress_Level: str


# Home Route
@app.get("/")
def home():
    return {
        "message": "Mental Health Score Prediction API is running"
    }


# Prediction Route
@app.post("/predict")
def predict(data: MentalHealthInput):

    input_data = pd.DataFrame([data.model_dump()])

    # Group Countries
    def group_countries(country):
        if country in top_countries:
            return country
        else:
            return "Other"

    input_data["Grouped_country"] = input_data["Country"].apply(
        group_countries
    )

    # Handle Physical Activity
    input_data["Physical_Activity_Hours"] = (
        input_data["Physical_Activity_Hours"].clip(lower=0)
    )

    # Select Features
    feature_col = [
        "Study_Hours",
        "Age",
        "Avg_Daily_Usage_Hours",
        "Daily_Unlocks",
        "Physical_Activity_Hours",
        "Sleep_Hours_Per_Night",
        "Stress_Level",
        "Gender",
        "Academic_Level",
        "Most_Used_Platform",
        "Purpose_Of_Use",
        "Grouped_country"
    ]

    input_data = input_data[feature_col]

    # Model Prediction
    prediction = model.predict(input_data)

    return {
        "predicted_mental_health_score": round(float(prediction[0]), 2)
    }
