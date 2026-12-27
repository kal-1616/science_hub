import csv
import os
from datetime import datetime

HISTORY_FILE = "science_hub_history.csv"

def check_file():
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Operation", "Input", "Result"])
