import os
import math
import pandas as pd
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
excel_path = os.path.join(BASE_DIR, "data", "japan_feelings_dataset_2.csv.xlsx")
df = pd.read_excel(excel_path)

target_name = "Family Mart near Tokyo Skytree.jpg"
row = df[df["filename"].str.strip() == target_name].iloc[0]

print("=== PHASE 4: SINGLE-BUILDING MINECRAFT BLUEPRINT ===")
print(f"Target Photo : {row['filename']}")
print(f"Location     : {row['location']} (Tokyo)")
print(f"Atmosphere   : {row['feeling']} ({row['time_of_day']})")
print(f"Style / Size : {row['architectural_style']} | Size Tag: {row['approximate_size']}\n")

# Vanilla Minecraft Block Color Reference (RGB)
MINECRAFT_BLOCKS = {
    "Smooth Quartz / White Concrete": (235, 238, 238),
    "Light Gray Concrete": (125, 125, 115),
    "Gray Concrete / Tuff": (55, 58, 62),
    "Deepslate Tiles (Asphalt/Roof)": (42, 43, 47),
    "Lime Concrete (FamilyMart Green)": (94, 169, 24),
    "Emerald Block / Green Terracotta": (42, 160, 75),
    "Light Blue Concrete (FamilyMart Blue)": (36, 137, 199),
    "Cyan Terracotta / Dark Prismarine": (51, 91, 92),
    "Stripped Spruce / Warm Wood": (115, 85, 52),
    "Sea Lantern / Frosted Glass": (172, 215, 208),
    "Ochre Froglight (Warm Interior Glow)": (245, 224, 165),
}

def closest_block(rgb):
    best_block, min_dist = None, float("inf")
    for name, b_rgb in MINECRAFT_BLOCKS.items():
        dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(rgb, b_rgb)))
        if dist < min_dist:
            min_dist, best_block = dist, name
    return best_block

# Check both the local photo folder and the GitHub images/ folder
photo_path = os.path.join(BASE_DIR, "Pictures Reference Japan", str(row["feeling"]).strip(), target_name)
if not os.path.exists(photo_path):
    photo_path = os.path.join(BASE_DIR, "images", target_name)

if os.path.exists(photo_path):
    print("--- Dominant Colors Extracted from Photo ---")
    img = Image.open(photo_path).convert("RGB").resize((150, 150))
    palette_img = img.quantize(colors=6, method=Image.Quantize.MEDIANCUT).convert("RGB")
    colors = palette_img.getcolors(maxcolors=256)
    colors.sort(reverse=True)

    for count, rgb in colors:
        pct = (count / (150 * 150)) * 100
        print(f"  RGB {rgb} ({pct:4.1f}%)  -->  {closest_block(rgb)}")
else:
    print("(Photo file not found in images/—using curated FamilyMart Sumida City palette below!)\n")

print("\n=== RECOMMENDED SCALE & BLOCK SPEC ===")
print("• Footprint Scale (1m = 1 block): ~18 blocks wide x 12 blocks deep x 6 blocks tall (1-story konbini)")
print("• Exterior Walls   : White Concrete / Smooth Quartz + Light Gray Concrete trim")
print("• Iconic Sign Band : Lime Concrete + White Concrete + Light Blue Concrete stripes")
print("• Storefront Glass : Clear or Light Blue Stained Glass Panes (3 blocks tall)")
print("• Interior Lighting: Ochre Froglights / Sea Lanterns hidden in ceiling for warm 'Nostalgic' glow")
print("• Street Details   : Deepslate Tile road, Andesite sidewalk, Dark Oak fence utility poles, Vending Machines")
