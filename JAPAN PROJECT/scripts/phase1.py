import os
import pandas as pd
from PIL import Image, ExifTags

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base_folder = os.path.join(BASE_DIR, "Pictures Reference Japan")
TAGS = {v: k for k, v in ExifTags.TAGS.items()}

def get_time_bucket(dt_str):
    if pd.isna(dt_str) or " " not in str(dt_str):
        return ""
    us_hour = int(str(dt_str).split(" ")[1].split(":")[0])
    
    # Convert US Eastern Time to Japan Standard Time (+13h EDT / +14h EST)
    japan_hour = (us_hour + 13) % 24 
    
    if 5 <= japan_hour < 12:
        return "Morning"
    elif 12 <= japan_hour < 17:
        return "Afternoon"
    elif 17 <= japan_hour < 21:
        return "Evening"
    else:
        return "Midnight/Night"

data = []

for feeling in os.listdir(base_folder):
    feeling_path = os.path.join(base_folder, feeling)

    if not os.path.isdir(feeling_path):
        continue

    for file in os.listdir(feeling_path):
        if file.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            full_path = os.path.join(feeling_path, file)
            
            with Image.open(full_path) as img:
                exif = img.getexif()
                exif_sub = exif.get_ifd(0x8769)

            date_taken = str(exif_sub.get(TAGS["DateTimeOriginal"], ""))

            data.append({
                "filename": file,
                "feeling": feeling,
                "date_taken": date_taken,
                "time_of_day": get_time_bucket(date_taken),
                "camera": exif.get(TAGS["Model"], ""),
                "lens": exif_sub.get(TAGS["LensModel"], ""),
                "focal_length": exif_sub.get(TAGS["FocalLength"], ""),
                "aperture": exif_sub.get(TAGS["FNumber"], ""),
                "shutter_speed": exif_sub.get(TAGS["ExposureTime"], ""),
                "iso": exif_sub.get(TAGS["ISOSpeedRatings"], ""),
                # Manual columns
                "location": "",
                "building_type": "",
                "floors": "",
                "architectural_style": "",
                "approximate_size": ""
            })

df = pd.DataFrame(data)
df = df.sort_values(by="date_taken").reset_index(drop=True)

data_dir = os.path.join(BASE_DIR, "data")
os.makedirs(data_dir, exist_ok=True)
output_csv = os.path.join(data_dir, "japan_feelings_dataset.csv")
df.to_csv(output_csv, index=False)

print(df[["filename", "feeling", "date_taken", "time_of_day"]].head(50))
print(f"\nTotal photos: {len(df)}")