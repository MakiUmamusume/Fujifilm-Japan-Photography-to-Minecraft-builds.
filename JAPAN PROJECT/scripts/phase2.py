import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
excel_path = os.path.join(BASE_DIR, "data", "japan_feelings_dataset_2.csv.xlsx")
df = pd.read_excel(excel_path)

for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].str.strip()

# Clean folder label typo for neat summary tables
df["feeling"] = df["feeling"].replace({"Nolstalgic": "Nostalgic"})

# Extract the first number from text like "3 floors" or "4-5" so stats work
df["floors_num"] = df["floors"].astype(str).str.extract(r"(\d+)").astype(float)

print("=== 1. FEELINGS BY WARD / LOCATION ===")
print(pd.crosstab(df["location"], df["feeling"], margins=True), "\n")

print("=== 2. BUILDING TYPES & STYLES BY FEELING ===")
print(pd.crosstab(df["building_type"], df["feeling"]), "\n")
print(pd.crosstab(df["architectural_style"], df["feeling"]), "\n")

print("=== 3. BUILDING HEIGHTS & APPROXIMATE SIZES ===")
print(df["floors_num"].describe().round(2))
print("\nSize distribution:")
print(df["approximate_size"].value_counts(), "\n")

print("=== 4. TIME OF DAY VS. FEELING ===")
print(pd.crosstab(df["time_of_day"], df["feeling"]), "\n")

print("=== 5. FUJIFILM CAMERA SETTINGS BY FEELING ===")
for col in ["focal_length", "aperture", "iso"]:
    df[col + "_num"] = pd.to_numeric(df[col], errors="coerce")

print(df.groupby("feeling")[["focal_length_num", "aperture_num", "iso_num"]].mean().round(1))
