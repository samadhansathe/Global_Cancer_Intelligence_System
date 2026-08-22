import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

csv_files = list(project_folder.rglob("*.csv"))

print("CSV files found:")

for file in csv_files:
    print(file)