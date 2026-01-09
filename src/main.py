"""
main.py

This file serves as the main entry point for the Weather Dashboard
application. It is responsible for safely starting the graphical
user interface and handling any unexpected startup errors.
"""

import sys
import traceback


def start_gui_application():
    """
    Starts the GUI application safely.

    This function imports and runs the GUI module while
    handling possible errors such as missing files or
    unexpected runtime issues.
    """
    try:
        # Import GUI function
        from gui import run_gui

        # Start the GUI
        run_gui()

    except ImportError as import_error:
        print("❌ Error: Failed to import the GUI module.")
        print("Please ensure that 'gui.py' exists in the project directory.")
        print("Details:", import_error)
        sys.exit(1)

    except Exception as general_error:
        print("❌ An unexpected error occurred while starting the application.")
        print("Error details:")
        traceback.print_exc()
        sys.exit(1)

    finally:
        print("Application has closed.")


def main():
    """
    Main function that controls program execution.
    """
    start_gui_application()


# -------------------------------------------------
# Program entry point
# -------------------------------------------------
if __name__ == "__main__":
    main()
