import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Foolproof path to the data/ folder (works from anywhere)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
excel_path = os.path.join(BASE_DIR, "data", "japan_feelings_dataset_2.csv.xlsx")

df = pd.read_excel(excel_path)
for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].str.strip()

df["feeling"] = df["feeling"].replace({"Nolstalgic": "Nostalgic"})

# 2. Pick our "Clues" (Features) and the "Answer" (Target)
feature_cols = ["location", "architectural_style", "focal_length", "aperture", "iso"]
clean_df = df[feature_cols + ["feeling"]].dropna().copy()

for num_col in ["focal_length", "aperture", "iso"]:
    clean_df[num_col] = pd.to_numeric(clean_df[num_col], errors="coerce")
clean_df = clean_df.dropna()

X = pd.get_dummies(clean_df[feature_cols], columns=["location", "architectural_style"])
y = clean_df["feeling"]

# 3. Split into Study Pile (80%) and Final Exam Pile (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# 4. Train a Random Forest AI model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Grade the Final Exam
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("=== PHASE 5: AI ATMOSPHERE PREDICTOR ===")
print(f"Exam Accuracy: {accuracy * 100:.1f}% (Random guessing across 5 feelings = 20.0%)\n")

print("--- Side-by-Side Test Results ---")
results = pd.DataFrame({"Actual Feeling": y_test.values, "AI Predicted": predictions})
print(results.to_string(index=False), "\n")

# 6. See WHICH clues the AI relied on most
importances = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
print("--- Top Clues the AI Used (Feature Importance) ---")
print((importances.head(8) * 100).round(1).astype(str) + "%")
