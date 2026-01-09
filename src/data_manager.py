import pandas as pd
import os
from datetime import datetime

DATA_FILE = "data/weather_history.csv"

def process_weather_json(data):
    """Extract relevant fields from API JSON"""
    processed = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
        "description": data["weather"][0]["description"],
        "datetime": datetime.now()
    }
    return pd.DataFrame([processed])

def save_to_csv(df, filename=DATA_FILE):
    """
    Append new weather data to CSV. Creates file if missing.
    Handles empty existing CSV files.
    """
    # Ensure the data folder exists
    if not os.path.exists("data"):
        os.makedirs("data")
    
    # Check if file exists and is non-empty
    if os.path.exists(filename) and os.path.getsize(filename) > 0:
        old_df = pd.read_csv(filename)
        df = pd.concat([old_df, df], ignore_index=True)
    
    # Save to CSV
    df.to_csv(filename, index=False)
