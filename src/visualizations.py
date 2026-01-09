"""
visualization.py

This module provides both static and interactive visualizations
for analyzing temperature trends across cities.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import pandas as pd


def plot_temperature_trend(df):
    """
    Plots a static temperature trend using Matplotlib and Seaborn.

    Parameters:
        df (pandas.DataFrame): DataFrame containing
        'datetime', 'temperature', and 'city' columns.
    """

    # -----------------------------
    # Input validation
    # -----------------------------
    if df is None:
        print("Error: No data provided.")
        return

    if not isinstance(df, pd.DataFrame):
        print("Error: Input is not a Pandas DataFrame.")
        return

    if df.empty:
        print("Error: DataFrame is empty.")
        return

    required_columns = ["datetime", "temperature", "city"]
    for column in required_columns:
        if column not in df.columns:
            print(f"Error: Missing column '{column}' in DataFrame.")
            return

    # -----------------------------
    # Plot configuration
    # -----------------------------
    try:
        plt.figure(figsize=(10, 5))

        sns.lineplot(
            data=df,
            x="datetime",
            y="temperature",
            hue="city",
            marker="o"
        )

        plt.title("Temperature Trend Over Time")
        plt.xlabel("Date and Time")
        plt.ylabel("Temperature (°C)")

        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()

        plt.show()

    except Exception as error:
        print("An error occurred while plotting the temperature trend.")
        print(error)


def interactive_temperature_chart(df):
    """
    Displays an interactive temperature trend chart using Plotly.

    Parameters:
        df (pandas.DataFrame): DataFrame containing
        'datetime', 'temperature', and 'city' columns.
    """

    # -----------------------------
    # Input validation
    # -----------------------------
    if df is None or not isinstance(df, pd.DataFrame) or df.empty:
        print("Error: Invalid or empty DataFrame.")
        return

    required_columns = ["datetime", "temperature", "city"]
    if not all(column in df.columns for column in required_columns):
        print("Error: DataFrame does not contain required columns.")
        return

    # -----------------------------
    # Create interactive chart
    # -----------------------------
    try:
        fig = px.line(
            df,
            x="datetime",
            y="temperature",
            color="city",
            title="Interactive Temperature Trend",
            markers=True
        )

        fig.update_layout(
            xaxis_title="Date and Time",
            yaxis_title="Temperature (°C)",
            hovermode="x unified"
        )

        fig.show()

    except Exception as error:
        print("An error occurred while creating the interactive chart.")
        print(error)
