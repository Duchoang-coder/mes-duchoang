"""Main entry point to run MES Messenger Server"""
import sys
import os

# Add package to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mes.gui.window import MessengerGUI


def main():
    """Start the messenger server GUI"""
    print("Starting MES Messenger Server...")
    app = MessengerGUI()
    app.run()


if __name__ == "__main__":
    main()
