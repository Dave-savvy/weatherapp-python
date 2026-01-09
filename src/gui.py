import tkinter as tk
from tkinter import messagebox, ttk
from api_handler import fetch_weather
from data_manager import process_weather_json, save_to_csv


def run_gui():
    """
    Main function that initializes and runs the Weather Dashboard GUI.
    """

    # -------------------------------
    # Window Setup
    # -------------------------------
    window = tk.Tk()
    window.title("Weather Dashboard")
    window.geometry("600x400")
    window.resizable(True, True)

    # -------------------------------
    # Theme Variables
    # -------------------------------
    current_theme = tk.StringVar(value="Light")
    city_history = []

    # -------------------------------
    # Theme Application Function
    # -------------------------------
    def apply_theme():
        """
        Applies light or dark theme to the application.
        """
        if current_theme.get() == "Dark":
            window.configure(bg="#2b2b2b")
        else:
            window.configure(bg="#f0f0f0")

    # -------------------------------
    # Sidebar Frame (Options Panel)
    # -------------------------------
    sidebar = tk.Frame(window, width=150)
    sidebar.pack(side="left", fill="y", padx=5, pady=5)

    tk.Label(sidebar, text="Options", font=("Arial", 12, "bold")).pack(pady=10)

    tk.Radiobutton(
        sidebar, text="Light Theme",
        variable=current_theme, value="Light",
        command=apply_theme
    ).pack(anchor="w")

    tk.Radiobutton(
        sidebar, text="Dark Theme",
        variable=current_theme, value="Dark",
        command=apply_theme
    ).pack(anchor="w")

    # -------------------------------
    # Main Content Area (Tabs)
    # -------------------------------
    content = tk.Frame(window)
    content.pack(side="right", expand=True, fill="both")

    notebook = ttk.Notebook(content)
    notebook.pack(expand=True, fill="both")

    # Create Tabs
    tab_current = ttk.Frame(notebook)
    tab_history = ttk.Frame(notebook)

    notebook.add(tab_current, text="Current Weather")
    notebook.add(tab_history, text="Search History")

    # -------------------------------
    # CURRENT WEATHER TAB
    # -------------------------------
    tk.Label(tab_current, text="Enter City:", font=("Arial", 11)).pack(pady=10)
    city_entry = tk.Entry(tab_current, width=30)
    city_entry.pack(pady=5)

    result_label = tk.Label(tab_current, text="", font=("Arial", 10))
    result_label.pack(pady=10)

    # -------------------------------
    # Weather Fetch Logic
    # -------------------------------
    def get_weather():
        """
        Fetches weather data for the entered city and updates the UI.
        """
        city = city_entry.get().strip()

        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return

        data = fetch_weather(city)

        if data:
            try:
                df = process_weather_json(data)
                save_to_csv(df)

                # Update UI
                result_label.config(
                    text=(
                        f"City: {city}\n"
                        f"Temperature: {df['temperature'][0]} °C\n"
                        f"Humidity: {df['humidity'][0]}%"
                    )
                )

                # Save city to history
                if city not in city_history:
                    city_history.append(city)
                    update_history_list()

            except Exception as error:
                messagebox.showerror("Processing Error", str(error))
        else:
            messagebox.showerror("API Error", "City not found or network issue.")

    tk.Button(
        tab_current,
        text="Fetch Weather",
        command=get_weather
    ).pack(pady=15)

    # -------------------------------
    # SEARCH HISTORY TAB
    # -------------------------------
    tk.Label(
        tab_history,
        text="Previously Searched Cities",
        font=("Arial", 11, "bold")
    ).pack(pady=10)

    history_listbox = tk.Listbox(tab_history, width=40)
    history_listbox.pack(pady=10)

    def update_history_list():
        """
        Updates the history listbox with searched cities.
        """
        history_listbox.delete(0, tk.END)
        for city in city_history:
            history_listbox.insert(tk.END, city)

    # -------------------------------
    # Export CSV Button
    # -------------------------------
    def export_message():
        """
        Confirms CSV export to the user.
        """
        messagebox.showinfo(
            "Export Successful",
            "Weather data has been saved to CSV file."
        )

    tk.Button(
        sidebar,
        text="Export CSV",
        command=export_message
    ).pack(pady=20)

    # -------------------------------
    # Initialize Theme & Run App
    # -------------------------------
    apply_theme()
    window.mainloop()
