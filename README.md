Weather Dashboard

A Python-based Weather Dashboard application that fetches live weather data from a free API, displays it in a desktop GUI, performs data processing, and provides interactive and static visualizations.

Table of Contents

Project Overview

Features

Technologies & Libraries

Installation

Project Structure

Usage

Screenshots

Data Sources

Contribution

License

User Manual

Project Overview

The Weather Dashboard allows users to:

Fetch current weather for any city worldwide

View 5-day weather forecasts (planned extension)

Save weather data to CSV files

Visualize temperature trends using static charts (Matplotlib/Seaborn) and interactive charts (Plotly)

Maintain a search history for previously searched cities

Switch between Light and Dark GUI themes

The project demonstrates Python GUI development, data processing, visualization, and error handling, making it ideal for ICT or data projects.

Features

Graphical User Interface (GUI) using Tkinter

Live data fetching from OpenWeatherMap API

Data processing with Pandas & NumPy

Static visualizations with Matplotlib & Seaborn

Interactive visualizations with Plotly

CSV export of weather data

Search history for previous city queries

Light/Dark theme switching

Robust error handling for API or input failures

Technologies & Libraries
Type	Library	Purpose
API	requests	Fetch live weather data
Data	pandas, numpy	Data processing & statistics
Static Visualization	matplotlib, seaborn	Static charts
Interactive Visualization	plotly	Interactive charts
GUI	tkinter	Desktop GUI
Utilities	os, sys	File handling & safe exit
Optional	logging	Log errors and app activity
Installation

Clone the repository:

git clone https://github.com/Dave-savvy/weatherapp-python.git
cd weather-dashboard


Create a virtual environment (recommended):

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt


Set up API key:

Obtain a free API key from OpenWeatherMap

Add it to api_handler.py:

API_KEY = "YOUR_API_KEY_HERE"

Project Structure
weather_dashboard/
│
├── main.py                  # Program entry point
├── gui.py                   # Tkinter GUI
├── api_handler.py           # API communication
├── data_manager.py          # Data processing & CSV export
├── visualization.py         # Static & interactive charts
├── requirements.txt         # Project dependencies
├── README.md
├── user_manual.md           # Step-by-step user guide
│
├── data/                    # Saved CSV files
│   ├── raw_weather.csv
│   ├── processed_weather.csv
│   └── forecast_weather.csv
│
├── logs/                    # Application logs
│   └── app.log
│
└── assets/
    └── screenshots/

Usage

Run the application:

python main.py


Enter a city name in the GUI text box.

Click "Fetch Weather" to retrieve live data.

View current temperature, humidity, and other details.

Use the CSV export button to save data.

Switch Light/Dark theme from the sidebar.

Access search history in the History tab.

Optional: Use interactive charts for trend visualization.

Screenshots

(Add screenshots here from assets/screenshots folder)

Current Weather Tab

Search History Tab

Interactive Plotly Chart

CSV Export Confirmation

Data Sources

Weather data provided by OpenWeatherMap API

Free API usage with limited requests per minute"# weatherapp-python" 
